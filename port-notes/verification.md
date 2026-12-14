# Android validation

The demo uses the review APK on a physical Android device. It shows taps on Android's on-screen keyboard entering the world seed. Gameplay starts in the volcanic vent and follows the cell through natural compound clouds. The editor sequence resumes a saved reproduction checkpoint from the same seed. It shows Auto-Evo, placement of a second cytoplasm and return to the stage. The edited cell is saved and reloaded offline.

| Check | Observed result |
| --- | --- |
| Android startup | The review APK reached the interactive menu on two physical Android devices. |
| Native bridge | Thrive native ABI 26 and Godot extension ABI 10 loaded. The Android native smoke test verified a real Jolt contact, both callback directions and 100 create/dispose cycles. |
| 16 KB Android | All packaged native ELF segments and APK offsets passed the 16 KB audit. The review APK cold-started three times in a 16 KB Android 16 AVD with page-size compatibility disabled and replayed the exact game save offline. |
| Seeded gameplay | A separate build with read-only tracing verified three independent runs that started from the normal menu on a physical Android device. Each recorded movement, natural resource uptake, a player Jolt contact, reproduction, one committed edit, Auto-Evo and return to the stage. |
| Offline save parity | Each resulting save loaded with no default network. All three matched the desktop fixture on seed `418072`, patch 6, generation 2 and two rotation-0 cytoplasms at `(0,0)` and `(0,-1)`. The emulator completed an independent run of the same loop. |

This is the Android microbe-stage feasibility build. The scope includes mapped inputs and the existing desktop-style editor. The separate signed iPhone probe and production touch controls are open.
