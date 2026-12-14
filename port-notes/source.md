# Source and build provenance

The preview comes from Thrive v2.0.0 at `4595d2a18502f738761c55afd63233531030b8ca`. The Android port changes are from `8b3723c19824bc63470e4061ee7956e7f5d7a990`. The review APK also incorporates the menu-signal fix in Thrive `f6b748115df082dcb9e257b9cd9b8c5fa19f383d` and the array-reader fix in RevolutionaryGamesCommon `3bd26a57af2d3327641ae6efc3962a1e85b1a72e`. [Upstream v2.0.0](https://github.com/Revolutionary-Games/Thrive/tree/4595d2a18502f738761c55afd63233531030b8ca)

The Git snapshot contains the patched code, the pinned dependency source and the original licenses. The 1,222 files stored in upstream Git LFS are unchanged. Each file in the exact build source was verified against its v2.0.0 Git LFS SHA-256. [Android runtime patch](../game/mobile-validation/android-runtime.patch) · [Android save array patch](../game/mobile-validation/android-save-array-reload.patch) · [Load Game signal patch](../game/mobile-validation/android-save-menu-signal.patch) · [Upstream dependency pins](../game/mobile-validation/upstream-submodules.txt) · [Upstream media checksums](upstream-lfs-sha256.txt)

The package uses a matching Godot 4.8 .NET editor and export template, .NET 10 Mono for Android ARM64 and the original C++ modules cross-compiled with Android NDK r29. The review APK uses the Compatibility renderer. Its SHA-256 is `af9e2917b53e24c6ec52c1f289059d4b1bc4160188a3371eb996e8991e5cc876`. [Build recipe](../game/mobile-validation/BUILD.md)

## Prepare the full source tree

From the review repository, use an existing hydrated v2.0.0 checkout or fetch it with Git LFS. The helper validates the asset contents before copying them into a new Android build directory.

```bash
git clone --branch v2.0.0 --depth 1 https://github.com/Revolutionary-Games/Thrive.git ../thrive-v2.0.0
git -C ../thrive-v2.0.0 lfs pull
python3 port-notes/hydrate-upstream-assets.py ../thrive-v2.0.0 ../thrive-android-build
```

Follow `mobile-validation/BUILD.md` in the resulting directory. [Git LFS setup](../game/doc/setup_instructions.md)
