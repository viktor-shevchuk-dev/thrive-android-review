# Thrive 2.0.0 Android validation source

This archive contains the modified Thrive sources and pinned vendor trees for the private Android test APK. The base is Thrive v2.0.0 at `4595d2a18502f738761c55afd63233531030b8ca`. The Android patch is already applied. The asset files and Godot import settings used to build the APK are included. [Upstream source and credits](https://github.com/Revolutionary-Games/Thrive/tree/4595d2a18502f738761c55afd63233531030b8ca)

The review build includes the Android array reader correction from Common commit `3bd26a57af2d3327641ae6efc3962a1e85b1a72e` and the Load Game signal correction from Thrive commit `f6b748115df082dcb9e257b9cd9b8c5fa19f383d`. Both changes are applied in this archive. The Git review keeps the two patches with the original port patch and the pinned dependency list.

The repository's `LICENSE.txt`, `assets/LICENSE.txt` and dependency license files accompany the code and assets. Thrive code is GPLv3-or-later. Most art and audio fall under CC BY-SA 3.0 with the exceptions and credits described in the included notices. [Thrive code license](https://github.com/Revolutionary-Games/Thrive/blob/v2.0.0/LICENSE.txt) · [Thrive asset notices](https://github.com/Revolutionary-Games/Thrive/blob/v2.0.0/assets/LICENSE.txt)

## Build the Android debug APK

The tested host was Linux x86-64. Install the Godot 4.8 .NET editor and matching export templates, .NET SDK 10.0.405, Android platform 36, build-tools 36.1.0, NDK r29 `29.0.14206865`, JDK 17, CMake and Ninja. The engine is Godot `6b1d9928d` and the package uses .NET 10.0.16 Mono for ARM64. Configure the Android SDK and Java paths in the Godot editor. [Godot source](https://github.com/godotengine/godot/tree/4.8-stable) · [.NET runtime source](https://github.com/dotnet/runtime/tree/v10.0.16)

From the extracted source tree, set `ndk` to the NDK's absolute directory. Use the existing upstream desktop-native fetch step for Linux editor integration.

```bash
dotnet build --nologo -m:2
dotnet run --no-build --project Scripts -- native Fetch Install --debug true --platform Linux
mkdir -p build-android/api
(cd build-android/api && godot --headless --dump-extension-api --dump-gdextension-interface)
cmake -S . -B build-android/native -G Ninja \
  -DCMAKE_TOOLCHAIN_FILE="$ndk/build/cmake/android.toolchain.cmake" \
  -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-24 \
  -DANDROID_STL=c++_shared -DCMAKE_BUILD_TYPE=Release \
  -DTHRIVE_AVX=OFF -DTHRIVE_LTO=OFF -DTHRIVE_DISTRIBUTION=ON \
  -DTHRIVE_GODOT_API_FILE:PATH="$PWD/build-android/api" \
  -DGODOTCPP_TARGET=template_release \
  -DGODOTCPP_BUILD_PROFILE="$PWD/mobile-validation/godot-cpp-android-profile.json"
cmake --build build-android/native --parallel 3 --target thrive_native thrive_extension
mkdir -p lib/android/arm64 builds
cp build-android/native/src/native/libthrive_native_without_avx.so lib/android/arm64/
cp build-android/native/src/extension/libthrive_extension_without_avx.so lib/android/arm64/
UseMonoRuntime=true godot --headless --editor --export-debug "Android ARM64 Validation" \
  "$PWD/builds/Thrive-Android-Validation.apk"
zipalign -c -P 16 -v 4 builds/Thrive-Android-Validation.apk
apksigner verify --verbose builds/Thrive-Android-Validation.apk
```

Allow several gigabytes of free space for the Godot imports and simultaneous APK copies during signing. This build uses the Compatibility renderer, Android minimum SDK 24 and target SDK 36. The separate `runtime-probe` directory contains the small startup and memory page size test.

The review APK keeps the native libraries and Android manifest from the signed revision 2 validation package. Its build updated the `Thrive.dll` and `SharedBase.dll` managed assemblies and their symbols, then realigned and re-signed the package. A fresh export from this source produces the same configured game with a local debug signature. Use the same signer when updating an existing Android installation.

Android validation revision 2 uses Android physical key labels and disables the optional news feed from the validation preset. The bundled `android-startup-smoke.py` checks the native library versions, offline startup and three cold launches on an ADB target.
