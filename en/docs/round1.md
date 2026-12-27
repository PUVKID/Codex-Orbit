# Codex Orbit revision 1 · Command-line watcher and local records

[Project overview](../README.md) · [한국어 · 1차](../../history/01차/README.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

The first revision watches the current user's local session JSONL and maintains state, notification and diagnostic records.

<div id="reading-level-1"></div>

## Level 1 · Beginner

### Find what the watcher recorded

Follow a local event from a session record to the recorded watcher state. The watcher was operated from the command line.

[같은 수준의 한국어 설명](../../history/01차/README.md#user-content-reading-level-1) · [Next: 2](round2.md#user-content-reading-level-1)

<div id="reading-level-2"></div>

## Level 2 · Explorer

### Distinguish the three outputs

The state JSON describes the watcher. Notifications represent observed changes, and diagnostic JSONL records operational details.

[같은 수준의 한국어 설명](../../history/01차/README.md#user-content-reading-level-2) · [Next: 2](round2.md#user-content-reading-level-2)

<div id="reading-level-3"></div>

## Level 3 · Practitioner

### Match a notice with its source event

Find the relevant event in the local record and compare it with the notification and stored state. Check the diagnostic record if an expected event is missing.

[같은 수준의 한국어 설명](../../history/01차/README.md#user-content-reading-level-3) · [Next: 2](round2.md#user-content-reading-level-3)

<div id="reading-level-4"></div>

## Level 4 · Advanced

### Read the process and input boundaries

The watcher uses a lock to prevent duplicate execution and places limits on the amount read from files and individual records.

[같은 수준의 한국어 설명](../../history/01차/README.md#user-content-reading-level-4) · [Next: 2](round2.md#user-content-reading-level-4)

<div id="reading-level-5"></div>

## Level 5 · Expert

### Interpret the preserved source as an early implementation

The command-line snapshot shows what records are read and written. Use matching inputs and an execution record when claiming that an event was observed in a specific run.

[같은 수준의 한국어 설명](../../history/01차/README.md#user-content-reading-level-5) · [Next: 2](round2.md#user-content-reading-level-5)
