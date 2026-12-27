<!-- ky-reader:start -->
<p><a href="../README.md">Overview</a> &nbsp;·&nbsp; <a href="../../history/42%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp;·&nbsp; <a href="round42.md">English</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Codex-Orbit&amp;view=doc&amp;file=en%2Fdocs%2Fround42.md">Open explorer ↗</a></p>
<p><a href="#user-content-reading-level-1">Level 1 · Beginner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-2">Level 2 · Explorer</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-3">Level 3 · Practitioner</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-4">Level 4 · Advanced</a> &nbsp;·&nbsp; <a href="#user-content-reading-level-5">Level 5 · Expert</a></p>
<!-- ky-reader:end -->

# Round 42 · Astryx native UI source

[Revision index](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Codex-Orbit&view=doc&file=en%2Fdocs%2Fround42.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../history/42차/docs/차수설명.md)

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Previous guide in the index · 41](round41.md#user-content-reading-level-1) · [Next guide in the index · 43](round43.md#user-content-reading-level-1)

[한국어 · same level](../../history/42%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

Historical source and the running app are distinct.

| Item | Change and behavior | Evidence scope |
| :---: | :--- | :--- |
| **Publication** | Revision 42 Astryx UI development source | Source material archived separately from the revision 44 release record |
| **UI** | Preserve navigation, tasks, settings and history routes | No new functional experiment or performance-improvement claim |
| **Theme** | Retain palette and persistent light/dark/system selection | Nanum Gothic Bold700 font |

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Previous guide in the index · 41](round41.md#user-content-reading-level-2) · [Next guide in the index · 43](round43.md#user-content-reading-level-2)

[한국어 · same level](../../history/42%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

Historical source and the running app are distinct.

| Item | Change and behavior | Evidence scope |
| :---: | :--- | :--- |
| **Flow** | Current palette → Rust QSS compiler → Qt stylesheet → widgets | Actual subprocess call on startup and theme switching |
| **Spacing** | 4px scale, page24px, panel20px, control gaps8–12px | 44px minimum controls and10px radius |
| **Small window** | Put observatory navigation in QScrollArea | Short windows require scrolling; navigation visibility checked |

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Previous guide in the index · 41](round41.md#user-content-reading-level-3) · [Next guide in the index · 43](round43.md#user-content-reading-level-3)

[한국어 · same level](../../history/42%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

Historical source and the running app are distinct.

| Item | Change and behavior | Evidence scope |
| :---: | :--- | :--- |
| **Source** | 55 Python files under source/src and a symbol-location index | Revision source copy, not an executable or installer |
| **Dependencies** | Preserve original requirements, font and licenses | Do not copy user settings, default instructions, large motion caches or model assets |
| **Rust path** | ASTRYX_THEME_ENGINE or astryx-theme.exe on PATH | Propagate errors when a compatible compiler is unavailable |

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Previous guide in the index · 41](round41.md#user-content-reading-level-4) · [Next guide in the index · 43](round43.md#user-content-reading-level-4)

[한국어 · same level](../../history/42%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

Historical source and the running app are distinct.

| Item | Change and behavior | Evidence scope |
| :---: | :--- | :--- |
| **States** | Connect hover, focus, selected and disabled controls through QSS | Do not modify running processes, notifications or installation state |
| **Cache** | Palette-specific lru_cache with maxsize24 | Do not disguise compiler failures as a successful theme |
| **Errors** | Propagate nonzero exit, empty stdout and TimeoutExpired as RuntimeError | Three inherited controlled failures differ from naturally occurring defects |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Previous guide in the index · 41](round41.md#user-content-reading-level-5) · [Next guide in the index · 43](round43.md#user-content-reading-level-5)

[한국어 · same level](../../history/42%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

Historical source and the running app are distinct.

| Item | Change and behavior | Evidence scope |
| :--- | :--- | :--- |
| **Original delta** | Modify app, observatory_panel and theme; add astryx_theme relative to41 | Zero Python deletions; separately disclose one public compiler-path adjustment |
| **Inherited Qt evidence** | Isolated Settings persistence in two modes. Offscreen QTest at Qt window widths of 1,120 and 740, in both themes. | Not physical OS input, tray, notification delivery, full-GPU or installer validation |
| **Freeze** | 55 source hashes, actual source diff and independent UI review | The shared Rust root was not frozen then; not a full-distribution approval |
| **Revision relation** | Revision 42 is a separate UI branch from 41. Revision 43 retains its historical comparison with 41. | The comparison does not establish that Revisions 43 and 44 incorporate all of Revision 42. |
