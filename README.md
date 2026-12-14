# Thrive 2.0.0 Android review

Technical preview for Revolutionary Games Studio. The Android ARM64 build runs Thrive's original microbe stage, organism editor, Auto-Evo and save system in Godot 4.8 .NET with the original Jolt physics and Thrive Godot extension.

## Try the build

- Download the APK, the gameplay recording and the SHA-256 checksums from the [Android review release](../../releases/tag/android-review-v2.0.0).
- Install the review APK on an ARM64 Android device. The internal package is `org.example.thrivevalidation`.
- Use mapped controls for the microbe stage and editor. An external keyboard and pointer work. The recording uses ADB input. Use WASD to swim, M when reproduction is ready, a pointer click to place an organelle, and F5 and F9 to save and reload.

```bash
adb install -r Thrive-Android-Validation-v2-load-fixes.apk
```

The review build demonstrates the original microbe loop. Touch-first gameplay and editor controls are future product work. [What was tested](port-notes/verification.md)

## Review and rebuild

The [game directory](game) contains the port and its dependency source for code review. Download the corresponding source archive from the release for a build tree with hydrated upstream Git LFS media. The archive includes the Godot import settings, build instructions and notices. [Build instructions](game/mobile-validation/BUILD.md) · [Source provenance and changes](port-notes/source.md)

Thrive and the in-game footage are credited to Revolutionary Games Studio and the Thrive contributors. The code is GPLv3-or-later. Most art and audio are CC BY-SA 3.0 with the exceptions and credits documented by the project. [Upstream project](https://github.com/Revolutionary-Games/Thrive/tree/4595d2a18502f738761c55afd63233531030b8ca) · [Code license](game/LICENSE.txt) · [Asset license](game/assets/LICENSE.txt) · [Asset credits and exceptions](game/assets/README.txt)
