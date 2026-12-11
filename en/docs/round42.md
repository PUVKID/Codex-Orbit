<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../history/42%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round42.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Codex-Orbit&amp;view=doc&amp;file=en%2Fdocs%2Fround42.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 42 · Astryx native UI source

[한국어](../../history/42차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

**Historical source and the running app are distinct.**

| Item | Change and behavior | Evidence scope |
| :---: | :--- | :--- |
| **Publication** | Previously omitted revision42 Astryx UI source | Does not replace public revision44 or the installed app |
| **UI** | Preserve navigation, tasks, settings and history routes | No new functional experiment or performance-improvement claim |
| **Theme** | Retain palette and persistent light/dark/system selection | Nanum Gothic Bold700 font |

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

**Historical source and the running app are distinct.**

| Item | Change and behavior | Evidence scope |
| :---: | :--- | :--- |
| **Flow** | Current palette → Rust QSS compiler → Qt stylesheet → widgets | Actual subprocess call on startup and theme switching |
| **Spacing** | 4px scale, page24px, panel20px, control gaps8–12px | 44px minimum controls and10px radius |
| **Small window** | Put observatory navigation in QScrollArea | Short windows require scrolling; navigation visibility checked |

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

**Historical source and the running app are distinct.**

| Item | Change and behavior | Evidence scope |
| :---: | :--- | :--- |
| **Source** | 55 Python files under source/src and a symbol-location index | Revision source copy, not an executable or installer |
| **Dependencies** | Preserve original requirements, font and licenses | Do not copy user settings, default instructions, large motion caches or model assets |
| **Rust path** | ASTRYX_THEME_ENGINE or astryx-theme.exe on PATH | Propagate errors when a compatible compiler is unavailable |

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

**Historical source and the running app are distinct.**

| Item | Change and behavior | Evidence scope |
| :---: | :--- | :--- |
| **States** | Connect hover, focus, selected and disabled controls through QSS | Do not modify running processes, notifications or installation state |
| **Cache** | Palette-specific lru_cache with maxsize24 | Do not disguise compiler failures as a successful theme |
| **Errors** | Propagate nonzero exit, empty stdout and TimeoutExpired as RuntimeError | Three inherited controlled failures differ from naturally occurring defects |

<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

**Historical source and the running app are distinct.**

| Item | Change and behavior | Evidence scope |
| :--- | :--- | :--- |
| **Original delta** | Modify app, observatory_panel and theme; add astryx_theme relative to41 | Zero Python deletions; separately disclose one public compiler-path adjustment |
| **Inherited Qt evidence** | Two-mode isolated Settings persistence; QTest/offscreen at1120/740 widths and both themes | Not physical OS input, tray, notification delivery, full-GPU or installer validation |
| **Freeze** | 55 source hashes, actual source diff and independent UI review | The shared Rust root was not frozen then; not a full-distribution approval |
| **Revision relation** | 42 is a separate UI branch from41; preserve43’s historical comparison against41 | Do not claim42 was incorporated into all of43/44 |
