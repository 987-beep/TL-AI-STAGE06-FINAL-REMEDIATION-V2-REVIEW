# Independent Reviewer Notes — Stage 06 V2 Correction

1. **Test Log:** `logs/stage06_remediation_v2_tests.log` (`68/68` passing).
2. **Hardware Classifications:**
   - Physical camera (`Lenovo EasyCamera`, index 0): **Real hardware** (`startup=1948.31 ms`, `first_frame=31.73 ms`, `shutdown=361.82 ms`).
   - Physical speaker (`Speakers (Realtek High Definition Audio)`): **Real hardware** (Piper EN playback `3.418 s`, active `waveOutReset` barge-in `15.8 ms`).
   - Physical microphone: **`NOT_RUN_NO_MIC_DEVICE`** (`waveInGetNumDevs() == 0`). Simulated PCM backend used only for ownership, overflow, and PCM-to-turn verification.
