from datetime import date
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import threading
import time
import unittest
import zipfile

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from design_sync47 import DesignSync, install, remote_design, remote_frame
from regional_calendar46 import get_mode, set_mode


MONTH = "2037-12"
DAY = date(2037, 12, 1)
MANIFEST_ID = "public-manifest-test"
PACK_ID = "public-art-pack-test"


def make_pack(title, month=MONTH):
    pictures = []
    for n in range(24):
        frame = Image.new("RGBA", (40, 40))
        ImageDraw.Draw(frame).rectangle((n + 1, 6, n + 9, 22), fill=(40, 180, 20, 255))
        pictures.append(frame)
    gif = io.BytesIO()
    pictures[0].save(gif, format="GIF", save_all=True, append_images=pictures[1:],
                     duration=100, disposal=2, loop=0)
    raw = io.BytesIO()
    with zipfile.ZipFile(raw, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("calendar.json", json.dumps({
            "schema_version": 1,
            "month": month,
            "dates": {month + "-01": {
                "render_key": "test_design",
                "name": title,
                "theme": "test",
                "gif": "test.gif",
            }},
        }))
        archive.writestr("test.gif", gif.getvalue())
    return raw.getvalue()


class LiveArtTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name) / "user-settings"
        self.config = {"manifest_file_id": MANIFEST_ID}
        self.files = {}
        self.calls = []
        self.offline = False
        self.service = DesignSync(self.directory, self.config, self.download)
        self.addCleanup(self.service.close)
        old_mode = get_mode()
        self.addCleanup(set_mode, old_mode)
        self.addCleanup(install, None)
        set_mode("monthly")
        install(self.service)

    def download(self, key, size):
        self.calls.append(key)
        if self.offline:
            raise OSError("controlled network outage")
        return self.files[key]

    def publish(self, revision, title, month=MONTH):
        raw = make_pack(title, month)
        self.files[PACK_ID] = raw
        self.files[MANIFEST_ID] = json.dumps({
            "schema_version": 1,
            "revision": revision,
            "months": {month: {
                "file_id": PACK_ID,
                "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
            }},
        }).encode()

    def test_download_and_playback_create_no_files_or_directories(self):
        self.publish(1, "First")
        self.assertEqual(self.service.refresh(MONTH)["state"], "updated")
        design = remote_design(DAY, "KR")
        self.assertEqual(design.title, "First")
        first = remote_frame(design, 0, "KR")
        second = remote_frame(design, .8, "KR")
        self.assertNotEqual(bytes(first.constBits()), bytes(second.constBits()))
        self.assertEqual(first.pixelColor(0, 0).alpha(), 0)
        self.assertFalse(self.directory.exists())
        self.assertEqual(self.service.refresh(MONTH)["state"], "current")
        self.assertEqual(self.calls.count(PACK_ID), 1)

    def test_invalid_or_offline_replacement_preserves_in_flight_and_current_frames(self):
        self.publish(1, "First")
        self.service.refresh(MONTH)
        old = remote_design(DAY, "KR")
        self.publish(2, "Second")
        valid_pack = self.files[PACK_ID]
        self.files[PACK_ID] = b"bad"
        with self.assertRaises(ValueError):
            self.service.refresh(MONTH)
        self.assertEqual(remote_design(DAY, "KR").title, "First")
        self.offline = True
        with self.assertRaises(OSError):
            self.service.refresh(MONTH)
        self.assertFalse(remote_frame(old, .5, "KR").isNull())
        self.offline = False
        self.files[PACK_ID] = valid_pack
        self.assertEqual(self.service.refresh(MONTH)["revision"], 2)
        self.assertEqual(remote_design(DAY, "KR").title, "Second")
        self.assertFalse(remote_frame(old, .5, "KR").isNull())
        self.publish(1, "Stale")
        with self.assertRaises(ValueError):
            self.service.refresh(MONTH)
        self.assertEqual(remote_design(DAY, "KR").title, "Second")

    def test_removed_month_refresh_releases_active_pack_but_existing_frame_still_works(self):
        self.publish(1, "Old")
        self.service.refresh(MONTH)
        old = remote_design(DAY, "KR")
        self.files[MANIFEST_ID] = json.dumps({
            "schema_version": 1, "revision": 2, "months": {},
        }).encode()
        self.assertEqual(self.service.refresh(MONTH)["state"], "not_prepared")
        self.assertIsNone(remote_design(DAY, "KR"))
        self.assertFalse(remote_frame(old, .5, "KR").isNull())

    def test_ready_months_are_bounded_in_a_running_session(self):
        for index in range(1, 9):
            month = f"2038-{index:02}"
            self.publish(index, f"Package {index}", month)
            self.service.refresh(month)
        self.assertEqual(len(self.service.packages), 6)
        self.assertNotIn(("2038-01", ""), self.service.packages)
        self.assertIn(("2038-08", ""), self.service.packages)
        self.assertFalse(self.directory.exists())

    def test_navigation_supersedes_network_work_and_coalesces_to_latest_month(self):
        first_started = threading.Event()
        release_first = threading.Event()
        last_loaded = threading.Event()
        self.addCleanup(release_first.set)
        first_month = "2038-01"
        last_month = "2038-03"
        first_id = "public-pack-january"
        last_id = "public-pack-march"
        raw = {first_id: make_pack("January", first_month), last_id: make_pack("March", last_month)}
        manifest = json.dumps({
            "schema_version": 1,
            "revision": 1,
            "months": {
                month: {"file_id": key, "bytes": len(raw[key]), "sha256": hashlib.sha256(raw[key]).hexdigest()}
                for month, key in ((first_month, first_id), (last_month, last_id))
            },
        }).encode()

        def download(key, limit):
            self.calls.append(key)
            if key == MANIFEST_ID:
                if not first_started.is_set():
                    first_started.set()
                    if not release_first.wait(2):
                        raise TimeoutError("test navigation did not release the manifest")
                return manifest
            if key == last_id:
                last_loaded.set()
            return raw[key]

        self.service.download = download
        self.service.last_app_check = time.monotonic()
        self.service.request_region(first_month, "KR", None, regional=False)
        self.service.start()
        self.addCleanup(self.service.thread.join, 2)
        self.addCleanup(self.service.close)
        self.assertTrue(first_started.wait(2))
        self.service.request_region("2038-02", "KR", None, regional=False)
        self.service.request_region(last_month, "KR", None, regional=False)
        release_first.set()
        self.assertTrue(last_loaded.wait(2))
        self.assertEqual(self.calls, [MANIFEST_ID, MANIFEST_ID, last_id])

    def test_restarted_service_has_no_remote_artwork_from_legacy_disk_cache(self):
        self.publish(1, "Old disk copy")
        raw = self.files[PACK_ID]
        digest = hashlib.sha256(raw).hexdigest()
        legacy = self.directory / "design-sync47"
        legacy.mkdir(parents=True, exist_ok=True)
        pack_path = legacy / (digest + ".zip")
        marker = legacy / (MONTH + ".active.json")
        pack_path.write_bytes(raw)
        marker.write_text(json.dumps({"month": MONTH, "sha256": digest, "revision": 1}), encoding="utf8")
        self.offline = True
        restarted = DesignSync(self.directory, self.config, self.download)
        self.addCleanup(restarted.close)
        install(restarted)
        with self.assertRaises(OSError):
            restarted.refresh(MONTH)
        self.assertIsNone(remote_design(DAY, "KR"))
        self.assertEqual(pack_path.read_bytes(), raw)
        self.assertTrue(marker.is_file())


if __name__ == "__main__":
    unittest.main()

