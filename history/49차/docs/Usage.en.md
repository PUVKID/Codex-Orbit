# Codex Orbit 4.9.0 · User guide

This guide describes **4.9.0**. Run the standalone EXE, or use the setup EXE for a per-user installation with a desktop shortcut. Application features and the ongoing daily-art production are separate: unprepared future dates and missing artwork-name translations are not presented as completed artwork.

## Open the app and widget

Use the navy header’s **Display and widget** button for settings. The left navigation opens **Change history**, **Usage limits** and **Notification center**. Select a history entry to compare previous and current model or reasoning settings and inspect the available public explanation. History replay shows saved activity without changing Codex settings.

The transparent desktop widget displays a single rotating daily pixel artwork subject without rings. Click it for details, drag to move, and drag the right or bottom edge to resize. A compact 2×2 HUD groups usage, weather and time information with weather icons. Unavailable values and earlier observations are marked explicitly.

## Display and motion

Choose System, Light or Dark, a UI language and text size. All 20 app UI languages are ready and have passed actual Controller language-switch checks. This covers app-owned labels; original chat titles, task descriptions and other event text keep their original language. Artwork-name translation into all 20 languages is unfinished.

Rotation speed changes the artwork’s movement without changing date or time. Pause and reduced motion control animation while monitoring and notifications continue. Quality options target **30 / 60 / 120 fps**; the selected target does not guarantee the display’s actual frame rate.

Open **Customize colors** to choose one of six palettes, enter accent and dark/light background HEX values, or use a color picker. Ambient light ranges from 0 to 100; 0 turns it off. Preview changes apply only within the settings dialog. **Apply** saves; **Cancel** keeps the previous settings. Restore defaults requires Apply. Invalid input prevents saving, and a save failure restores the saved settings. Original chosen colors are retained; display colors adapt for readable contrast, while daily-art colors stay unchanged.

## Notifications and task information

Choose any of the four screen corners; **bottom right** is the default. Cards form an aligned vertical stack. Entrance takes 1 second and exit takes 850 ms. Hover pauses dismissal, pin keeps a card open, and bookmark saves it in history. Changes hidden by the visible-card limit remain in history. Optional short sounds are off by default.

Cards distinguish model/reasoning changes, new assignments and resumed work. Exact model IDs and previous/current values remain visible. A public explanation and the assigned task are separated by a blank line. If no public task prose is available, an actually recorded native task name can be shown as **Task name**; it is an identifier, not a reconstruction of protected instructions. Missing values or motives are not invented. An observed-action fallback describes what was recorded, without claiming to explain the person’s intent.

On first launch, existing records establish a baseline without generating notifications for past events. Monitoring status and recovery are reported separately from model changes. Local evidence does not prove server model identity or private reasoning.

## Account limits, weather and location

Usage is the actual account-limit percentage returned through the signed-in Codex installation, **not an exact number of tokens remaining**. It refreshes automatically every 30 seconds. Unknown and stale values are distinguished from a genuine zero.

Status is checked every second. Weather is requested every **15 seconds** and automatic location every **120 seconds**, subject to provider Retry-After limits. Automatic mode estimates a location from the network/IP; VPNs and routing may select the wrong city. The current location link opens location correction: explicitly choose a city or address/place to update weather and event context, or return to Automatic mode. This is not GPS and does not promise address-level accuracy. Choosing only a country changes event context while retaining the weather location.

Search queries are sent to the named provider only when you search. Searching or cancelling does not save a manual choice. Check the city, administrative region and country before applying a result. Weather, humidity, precipitation, sunrise/sunset and local time use the selected location and provider data. Earlier or unavailable observations are labelled; precipitation includes the available backward-looking interval.

**Festivals and sources** distinguishes the event catalog from announced schedules. Exact announced dates can influence prepared special artwork; coverage does not guarantee every city festival or future schedule. Country-level rules and dates may change. When a matching special illustration is unprepared, the UI retains its preparation status or monthly fallback rather than claiming completed artwork.

## Daily artwork and downloads

The planned range is **2026-12-01 through 2099-12-31**: **877 months / 26,694 dates**. Currently **3,196 dates are prepared**, **23,498 remain**, and the inventory contains **3,508 subjects**. English labels cover **3,190 inventory subjects / 3,188 assigned dates**. These counts do not mean the whole range or all language names are finished.

The 4.9.0 source app’s Drive channel provides image/artwork data only, organized by **year / month / day**. Manifest revision **10** lists **103 monthly packages**. Public download, native-pixel rendering and offline-cache checks cover **578 dated models and English names**. These checks were made in source runtime; the packaged executable is checked separately for anonymous downloads; an installed background refresh is tracked separately. Hash checks validate downloaded content, and the cache supports already validated content offline. Missing or unverified assets remain unavailable rather than being counted as prepared.

Emoji use bundled **Unicode 17 / Twemoji 17.0.3** coverage: **5,225 sequences / 3,953 PNGs**, with vector UI controls and bundled text-font fallbacks. No OS emoji-font installation is required. Daily pixel artwork and emoji/UI icons are separate assets.

## Privacy, Markdown and updates

**Privacy mode** masks chat titles and task descriptions on screen, including open details and notifications. Saved originals remain unchanged. Keep private conversations, account details, live readings and personal paths out of shared screenshots or documents.

The optional basic Markdown starter is a starting point you choose to use. Review it for your project, remove private material, and explicitly place applicable instructions in that project’s supported `AGENTS.md`. The app does not automatically inject the starter into chats or expose protected instructions.

**Save diagnostics ZIP** exports whitelisted diagnostics locally. It excludes conversation/event originals, credentials and personal paths and does not upload the archive automatically.

**Check for updates** uses official `PUVKID/Codex-Orbit` GitHub HTTPS releases. The source update flow validates download size, SHA-256 and EXE format before offering installation and restart. It backs up the existing executable; on startup/restart failure it attempts to restore and start the previous one, preserving settings and Markdown. This verified source flow is **not evidence of a completed 4.9.0 release or actual upgrade**. A source run does not install itself as a distributed EXE.

## Sources and requirements

Windows 10/11 x64 and an OpenGL 3.3-capable graphics driver are required. App data are stored in the per-user data folder; uninstall does not silently erase saved personal data.

Weather: Open-Meteo. City-name data: Open-Meteo / GeoNames. Address/place search: Photon / OpenStreetMap, © OpenStreetMap contributors. Provider coverage and accuracy are limited; attribution and licenses remain available in the app and bundled notices. See [OpenStreetMap notice](../assets/OpenStreetMap-NOTICE.txt), [GeoNames license information](../assets/GeoNames-LICENSE.txt), [city-event sources](../assets/City-Festivals-NOTICE.txt), [emoji graphics license](../assets/emoji17/LICENSE-GRAPHICS) and [bundled font notices](../assets/fonts/NOTICE.md). Keep these notices with redistributed assets.
