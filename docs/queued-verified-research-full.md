# Full configuration comparison

Baseline: `e67ef19f9046f3946369e495739f3ad1ffc6101e`. This file itself is excluded.

~~~~~diff
diff --git a/.github/publication-queue.json b/.github/publication-queue.json
index 7c080ee..7c835a9 100644
--- a/.github/publication-queue.json
+++ b/.github/publication-queue.json
@@ -8,6 +8,13 @@
       "not_before": "2026-12-04T09:00:00+09:00",
       "payload_commit": "8e8ffa5403597f50e63a9b6f2523d227d3a5136e",
       "payload_sha256": "b706ecda727c93a14dc9d539c6c03c3462c1742ad18752d3a6c63881642151f0"
+    },
+    {
+      "id": "orbit47-source",
+      "date": "2026-12-06",
+      "not_before": "2026-12-06T09:00:00+09:00",
+      "payload_commit": "6ba033ea06f570cee2facd1b5cee39228b8c7e7b",
+      "payload_sha256": "172b692bbc6d4f0c04bafeddbf975a54b7e0f36819eefed69d71ca37d23cd8e0"
     }
   ]
 }
\ No newline at end of file
diff --git a/docs/queued-verified-research.md b/docs/queued-verified-research.md
new file mode 100644
index 0000000..91a772e
--- /dev/null
+++ b/docs/queued-verified-research.md
@@ -0,0 +1,10 @@
+# 누락 개발 이력 예약 / Verified research and development queue
+
+| Project | Scope | Review branch |
+|---|---|---|
+| 폐암 12·13·16차 · 결과·감사·조회 화면 / Lung CT rounds 12, 13 and 16 | Saved 40-condition aggregate run, authored audit-method documentation and read-only dashboard source; no new training, private images or received audit code. | [Source](https://github.com/PUVKID/Lung-CT-Privacy-Project/tree/53505a5fdcba307c38e74b17977c8d4a4ce6308b) |
+| Codex Orbit 47차 · 4.7.0 소스 보관본 / Codex Orbit revision 47 source archive | Selected source archive; held geometry recipes and assets omitted; original installed application unchanged. | [Source](https://github.com/PUVKID/Codex-Orbit/tree/ac53ffdc34af3d3231d81fa44ead892f23a5bbf4) |
+
+**Lung CT: 2026-12-05 09:00 KST; Orbit: 2026-12-06 09:00 KST. Retry 10:00 KST.** Existing allocations remain unchanged. Source preimages and payload hashes must match. Queue registration is not completed scheduled main publication. Original research and running apps remain untouched. No contribution-color guarantee.
+
+[설정 전체 비교 / Full configuration diff](queued-verified-research-full.md)
~~~~~
