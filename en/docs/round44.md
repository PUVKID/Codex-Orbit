# Revision 44 · consistent comparisons, controls and date-based widgets (3.13.0)

[Project overview](../README.md) · [Korean record](../../history/44%EC%B0%A8/README.md) · [Korean usage guide](../../docs/44%EC%B0%A8_%EB%82%B4%EB%B6%80%ED%99%94%EB%A9%B4%EA%B3%BC%EB%82%A0%EC%A7%9C%EB%B3%84%EC%9C%84%EC%A0%AF.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

Revision 44 brings the widget's previous/current comparison into the app's internal views. Date-specific fruit, flower and holiday graphics stay in the widget, and the weather behavior from Revision 43 is retained.

This guide summarizes the public revision record.

<div id="reading-level-1"></div>

## LEVEL 1 · Beginner

[Revision 47 source archive](orbit47.md#user-content-reading-level-1)

**Read previous and current values in one place**

The app presents previous and current model identifiers and effort values together. On narrow layouts it stacks the groups. A short recorded explanation comes first, and the longer text and evidence can be expanded when available.

[Same level in Korean](../../history/44%EC%B0%A8/README.md#user-content-reading-level-1) · [Previous release revision: 43](round43.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 · Explorer

[Revision 47 source archive](orbit47.md#user-content-reading-level-2)

**Distinguish the comparison from the calendar display**

The comparison uses model icons and effort bars; the date-based widget still uses fruit, flower, holiday and supported local-event graphics. The model icon identifies the displayed family rather than replacing the day's widget artwork.

[Same level in Korean](../../history/44%EC%B0%A8/README.md#user-content-reading-level-2) · [Previous release revision: 43](round43.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 · Practitioner

[Revision 47 source archive](orbit47.md#user-content-reading-level-3)

**Check controls, scale and motion in the running interface**

The release retains English and Korean, light and dark modes, custom colors and scaling. Notification placement can use any of the four corners of the available monitor area. The record checks successive notices, mid-animation closing, reduced motion and updates that keep the same placement.

[Same level in Korean](../../history/44%EC%B0%A8/README.md#user-content-reading-level-3) · [Previous release revision: 43](round43.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 · Advanced

[Revision 47 source archive](orbit47.md#user-content-reading-level-4)

**Trace the theme generation path**

The app invokes its bundled Astryx theme executable to generate Qt styles and caches the output by palette. A failed engine invocation, invalid output, invalid UTF-8 or timeout is surfaced as an error rather than accepted as an empty style. The existing native weather validator remains on the weather-response acceptance path.

[Same level in Korean](../../history/44%EC%B0%A8/README.md#user-content-reading-level-4) · [Previous release revision: 43](round43.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 · Expert

[Revision 47 source archive](orbit47.md#user-content-reading-level-5)

**Keep date coverage separate from render coverage**

The recorded calendar sweep covers 27,028 dates, 888 months and 18 leap days. The render check covers 141 distinct designs and 282 generated GPU frames. These are separate checks and do not establish that every design was individually judged by a person, that all local events are included, or that future provider data will be available.

[Same level in Korean](../../history/44%EC%B0%A8/README.md#user-content-reading-level-5) · [Previous release revision: 43](round43.md#user-content-reading-level-5)
