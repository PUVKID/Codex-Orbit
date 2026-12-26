# Revision 43 · one-minute weather requests and connection-scoped city correction (3.12.0)

[Project overview](../README.md) · [Korean record](../../history/43%EC%B0%A8/README.md) · [Korean usage guide](../../docs/43%EC%B0%A8_%EB%82%A0%EC%94%A8%EC%99%80%EC%9C%84%EC%B9%98.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

Revision 43 changes the weather update and location handling while retaining the Revision 41 notification design. Revision 42 is a separately preserved interface experiment.

This guide summarizes the public revision record.

<div id="reading-level-1"></div>

## LEVEL 1 · Beginner

**Distinguish a new request from a new observation**

Orbit requests weather for the same coordinates every 60 seconds. It displays the provider's weather timestamp separately from the time of the request. A successful one-minute request can return the same observation again.

[Same level in Korean](../../history/43%EC%B0%A8/README.md#user-content-reading-level-1) · [Previous release revision: 41](round41.md#user-content-reading-level-1) · [Next release revision: 44](round44.md#user-content-reading-level-1) · [Revision 42 separate UI source](round42.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## LEVEL 2 · Explorer

**Keep the two refresh intervals separate**

The app checks connection-based location on startup and every five minutes. A confirmed city correction is scoped to the matching connection and country. Moving within the same public IP may not be detected. The city center is the selected reference, rather than a device position reading.

[Same level in Korean](../../history/43%EC%B0%A8/README.md#user-content-reading-level-2) · [Previous release revision: 41](round41.md#user-content-reading-level-2) · [Next release revision: 44](round44.md#user-content-reading-level-2) · [Revision 42 separate UI source](round42.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## LEVEL 3 · Practitioner

**Check what the packaged build includes**

The portable executable and installer include the native weather-validation library. Automatic and manual city selection remain available. An installation update preserves the previous settings and history. Test the weather update separately from the location update.

[Same level in Korean](../../history/43%EC%B0%A8/README.md#user-content-reading-level-3) · [Previous release revision: 41](round41.md#user-content-reading-level-3) · [Next release revision: 44](round44.md#user-content-reading-level-3) · [Revision 42 separate UI source](round42.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## LEVEL 4 · Advanced

**Follow the native validation decision**

When the provider includes grid coordinates, the Rust library checks the great-circle distance from the requested coordinates. It accepts only finite coordinates within the allowed latitude and longitude ranges. A grid more than 25 km away or a missing validation library produces an error. Without provider grid coordinates, the request coordinates are still checked.

[Same level in Korean](../../history/43%EC%B0%A8/README.md#user-content-reading-level-4) · [Previous release revision: 41](round41.md#user-content-reading-level-4) · [Next release revision: 44](round44.md#user-content-reading-level-4) · [Revision 42 separate UI source](round42.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## LEVEL 5 · Expert

**Read the checks and their limits**

The public record reports 39 related Python checks and four Rust checks. It also records the initialization repair, correction of a country-code null error and earlier evidence reused for unchanged features. There is no measured before-and-after performance improvement or claim of building-level accuracy from an IP address.

[Same level in Korean](../../history/43%EC%B0%A8/README.md#user-content-reading-level-5) · [Previous release revision: 41](round41.md#user-content-reading-level-5) · [Next release revision: 44](round44.md#user-content-reading-level-5) · [Revision 42 separate UI source](round42.md#user-content-reading-level-5)
