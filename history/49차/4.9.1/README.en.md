# Revision 49 follow-up · Codex Orbit 4.9.1

[Revision index](../../../en/README.md) · [한국어](README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Codex-Orbit&view=doc&file=history%2F49%EC%B0%A8%2F4.9.1%2FREADME.en.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

This patch refines the small HUD, shared colors, model labels and startup screen. The original 4.9.0 candidate and its evidence remain preserved.

| Area | Change | Boundary |
|---|---|---|
| HUD | Adjusted text/default height; cached static HUD and separate bar animation | Actual EXE view/motion observations are distinct from source tests. |
| Color | Three HEX colors shared by preview, allowance bar, logo and startup | Saved palette transfer is checked independently. |
| Bar | Endpoint stays at the observed allowance | Decoration does not change the actual allowance. |
| Models | Original 6/6.1/6.2 versions replace a fixed legacy lookup | Bundled color emoji distinguish model, reasoning and fast settings. |
| Startup | A separate process paints the saved palette and exits | Custom-color paint, state transfer and termination are separate checks. |
| Locale | New color labels in 20 languages | Language labels do not imply all future artwork is complete. |

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Revision 49 · 4.9.0](../README.en.md#user-content-reading-level-1) · [4.9.2](../4.9.2/README.en.md#user-content-reading-level-1) · [Read this level in Korean](README.md#user-content-reading-level-1)

Read a smaller widget without losing its text and remaining-usage display. Choose three colors in settings; the preview, allowance bar and logo share them. The next launch uses the last saved colors in the loading screen.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Revision 49 · 4.9.0](../README.en.md#user-content-reading-level-2) · [4.9.2](../4.9.2/README.en.md#user-content-reading-level-2) · [Read this level in Korean](README.md#user-content-reading-level-2)

The model version is the original value from the record, not a substitute from a fixed list. The allowance is a measurement; the colors are presentation. The bar endpoint stays at the observed allowance while its animation is separate. Preview the three HEX colors before saving them.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Revision 49 · 4.9.0](../README.en.md#user-content-reading-level-3) · [4.9.2](../4.9.2/README.en.md#user-content-reading-level-3) · [Read this level in Korean](README.md#user-content-reading-level-3)

Update using the installer while preserving settings/history. Check that the saved palette reaches the HUD, logo and startup view. The loading overlay is a separate process and ends when the main view is ready. Actual installation, normal launch and account allowance observations are separate from source regressions.

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Revision 49 · 4.9.0](../README.en.md#user-content-reading-level-4) · [4.9.2](../4.9.2/README.en.md#user-content-reading-level-4) · [Read this level in Korean](README.md#user-content-reading-level-4)

Color logic and localized labels live in gradient491.py and gradient_labels491.py. Cache static HUD painting and animate the allowance bar separately. Pass through the original model version rather than a legacy fixed lookup. The startup_overlay48.py child receives the saved palette; state transfer, paint and termination have separate checks.

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Revision 49 · 4.9.0](../README.en.md#user-content-reading-level-5) · [4.9.2](../4.9.2/README.en.md#user-content-reading-level-5) · [Read this level in Korean](README.md#user-content-reading-level-5)

Keep the verified 19-module production-EXE equivalence, four UI combinations, four original kimbap/sushi frames, anonymous Drive download and custom startup-child checks separate. Same-hash installation, shortcut, normal run, saved-color transfer, transparent motion and actual account allowance are not interchangeable with source unit tests. The checks do not establish complete future artwork, a measured 120 FPS rate, or a completed online upgrade through public GitHub. The source already excludes held recipes: zero newly excluded items does not erase the historical 30-day hold record.

## Publication

Scheduled for December 16 at 09:00 KST, retry at 10:00. Publishing the final 4.9.1 release requires all four base packages plus this patch, with matching sizes/SHA-256 for both executables.

[Full comparison](comparison/README.md) · [4.9.0](../README.en.md) · [한국어](README.md)
