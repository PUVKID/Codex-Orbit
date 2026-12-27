<!-- ky-reader:start -->

[Overview](../../README.md) · [한국어](../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [English](level4.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Codex-Orbit&view=level&level=4)

[1 Beginner](level1.md) · [2 Explorer](level2.md) · [3 Practitioner](level3.md) · **4 Advanced** · [5 Expert](level5.md)

<!-- ky-reader:end -->

# LEVEL 4 - Advanced

Read the implementation by tracing record ingestion, presentation, and startup separately. Revision 49 documents the record reader and patch 4.9.1 documents the display changes. Revision 50 adds a dashboard on first run.

## Trace the main flows

| Boundary | What to inspect | What to verify |
| --- | --- | --- |
| Recent chat records | Revision 49 recent reader alongside the baseline scan | Process only complete records for the correct chat. Handle replacement and truncation. Keep a delayed old record from overriding a newer selection. |
| Allowance and HUD | Revision 49 and 4.9.1 HUD and gradient notes | Keep the recorded bar endpoint independent of the animation. Cache the static HUD separately. |
| Saved appearance | `gradient491.py`, `gradient_labels491.py`, and `startup_overlay48.py` in the 4.9.1 notes | Check palette parsing, translated labels, state transfer to the startup process, paint, and exit as separate behaviors. |
| First-run dashboard | `orbit_dashboard50.py`, `orbit_logo50.py`, and `panel_locales50.py` in the revision 50 file list | Identify which files own the initial dashboard, logo, and localized panel text. |

## Choose the right regression check

Exercise duplicate or delayed records before changing the reader. Test a saved custom palette and its startup handoff before changing the HUD. For remote date artwork, record delivery, decoding into memory, and on-screen rendering as separate checks. The revision 47 source notes describe validating a design bundle before applying it and retaining the last known-good bundle on failure.

## How the project evolved

| Revision | What changed | Where to read more |
| --- | --- | --- |
| 1–25 | The revision index lists the early preserved project records. | [Revision index and source records](../../../docs/REVISION_INDEX.md) |
| 26–28 | Phase and speed refinements, a documentation handoff in revision 27, and simpler alerts in revision 28. | [Versions and revision notes](../../../VERSIONS.md) |
| 10–14 | Notification layout, monitoring labels and orbit graphics. | [Revision 10](../round10.md#user-content-reading-level-4) · [Revision 11](../round11.md#user-content-reading-level-4) · [Revision 12](../round12.md#user-content-reading-level-4) · [Revision 13](../round13.md#user-content-reading-level-4) · [Revision 14](../round14.md#user-content-reading-level-4) |
| 15–20 | Frame playback, event records, branding and the design archive. | [Revision 15](../round15.md#user-content-reading-level-4) · [Revision 16](../round16.md#user-content-reading-level-4) · [Revision 17](../round17.md#user-content-reading-level-4) · [Revision 18](../round18.md#user-content-reading-level-4) · [Revision 19](../round19.md#user-content-reading-level-4) · [Revision 20](../round20.md#user-content-reading-level-4) |
| 1–4 | Local monitoring, the widget and account usage. | [Revision 1](../round1.md#user-content-reading-level-4) · [Revision 2](../round2.md#user-content-reading-level-4) · [Revision 3](../round3.md#user-content-reading-level-4) · [Revision 4](../round4.md#user-content-reading-level-4) |
| 5–9 | Delivery, graphics, accessible controls and multiple notices. | [Revision 5](../round5.md#user-content-reading-level-4) · [Revision 6](../round6.md#user-content-reading-level-4) · [Revision 7](../round7.md#user-content-reading-level-4) · [Revision 8](../round8.md#user-content-reading-level-4) · [Revision 9](../round9.md#user-content-reading-level-4) |
| 21–24 | Element frames, date rules, weather and widget layout. | [Revision 21](../round21.md#user-content-reading-level-4) · [Revision 22](../round22.md#user-content-reading-level-4) · [Revision 23](../round23.md#user-content-reading-level-4) · [Revision 24](../round24.md#user-content-reading-level-4) |
| 25–28 | Frame pacing, rotation controls, public guides and readable notifications. | [Revision 25](../round25.md#user-content-reading-level-4) · [Revision 26](../round26.md#user-content-reading-level-4) · [Revision 27](../round27.md#user-content-reading-level-4) · [Revision 28](../round28.md#user-content-reading-level-4) |
| 29–30 | The observatory and the return to calendar mode by default. | [Revision 29](../round29.md#user-content-reading-level-4) · [Revision 30](../round30.md#user-content-reading-level-4) · [Full revision index](../../../docs/REVISION_INDEX.md) |
| 31–36 | Appearance, location, pixel artwork and setup changes. | [Revision 31](../round31.md#user-content-reading-level-4) · [Revision 32](../round32.md#user-content-reading-level-4) · [Revision 33](../round33.md#user-content-reading-level-4) · [Revision 34](../round34.md#user-content-reading-level-4) · [Revision 35](../round35.md#user-content-reading-level-4) · [Revision 36](../round36.md#user-content-reading-level-4) |
| 37–40 | Notification history, monitoring and clearer model and effort displays. | [Revision 37](../round37.md#user-content-reading-level-4) · [Revision 38](../round38.md#user-content-reading-level-4) · [Revision 39](../round39.md#user-content-reading-level-4) · [Revision 40](../round40.md#user-content-reading-level-4) |
| 41–44 | Revision 42 kept the native UI source separately. Revisions 43 and 44 refined weather and the activity display. | [Revision 41](../round41.md#user-content-reading-level-4) · [Revision 42, same level](../round42.md#user-content-reading-level-4) · [Revision 43](../round43.md#user-content-reading-level-4) · [Revision 44](../round44.md#user-content-reading-level-4) · [Revision 43 release](https://github.com/PUVKID/Codex-Orbit/releases/tag/v3.12.0) |
| 47 | Notification graphics and update handling were preserved in a development source archive. | [Revision 47, same level](../orbit47.md#user-content-reading-level-4) |
| 49 · 4.9.0 and 4.9.1 | Faster detection of recent local settings records, more compact history and HUD, and a shared three-color palette. | [4.9.0, same level](../../../history/49차/README.en.md#user-content-reading-level-4) · [4.9.1, same level](../../../history/49차/4.9.1/README.en.md#user-content-reading-level-4) |
| 4.9.2–4.9.4 | Notifications and HUD readability, finer reasoning-effort labels, and localized territory names. | [4.9.2](../../../history/49차/4.9.2/README.en.md#user-content-reading-level-4) · [4.9.3](../../../history/49차/4.9.3/README.en.md#user-content-reading-level-4) · [4.9.4](../../../history/49차/4.9.4/README.en.md#user-content-reading-level-4) |
| 50 · 5.0.0 | The first-run dashboard, orbit logo, and ten color presets. | [Revision 50](../../../history/50차/README.en.md#user-content-reading-level-4) |

[English project overview](../../README.md) · [한국어](../../../docs/읽기안내/레벨4.md)
