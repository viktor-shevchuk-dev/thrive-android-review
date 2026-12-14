# Android validation

The physical demo was captured from the APK in the review release. The microbe starts in the volcanic vent, moves through natural compound clouds, reproduces, applies Auto-Evo and returns from the organism editor with a second cytoplasm. The run saves and reloads the edited cell with the default network disconnected.

| Check | Observed result |
| --- | --- |
| Android startup | The review APK reached the interactive menu on two physical Android devices. |
| Native bridge | Thrive native ABI 26 and Godot extension ABI 10 loaded. The Android native smoke test verified a real Jolt contact, both callback directions and 100 create/dispose cycles. |
| 16 KB Android | All packaged native ELF segments and APK offsets passed the 16 KB audit. The review APK cold-started three times in a 16 KB Android 16 AVD with page-size compatibility disabled and replayed the exact game save offline. |
| Seeded gameplay | A separate build with read-only tracing verified three independent runs on a physical Android device from the normal menu. Each recorded movement, natural resource uptake, a player Jolt contact, reproduction, one committed edit, Auto-Evo and return to the stage. |
| Offline save parity | Each resulting save loaded with no default network. All three matched the desktop fixture on seed `418072`, patch 6, generation 2 and two rotation-0 cytoplasms at `(0,0)` and `(0,-1)`. The emulator completed an independent run of the same loop. |

This is the Android microbe-stage feasibility build. The scope includes mapped inputs and the existing desktop-style editor. The separate signed iPhone probe and production touch controls are open.
