# TL AI SYSTEM — Stage 06 Honest Hardware & Latency Benchmark Report

**Script:** `evidence/benchmark_stage06.py`  
**Raw Evidence:** `evidence/stage06_benchmarks.json`  
**Timestamp (UTC):** `2026-12-12T11:36:20Z`  
**Host:** Windows 10 Home 22H2, Intel Core i3-6100T (2C/4T, 3.20 GHz), 15.88 GiB RAM, Intel HD Graphics 530  
**RAM Before / After:** `6.33 GiB` -> `6.18 GiB` available (`60.1%` -> `61.1%` used); CPU `17.1%` -> `34.4%`

## 1. Hardware Device Inventory

- **Cameras Detected:** `[0]` (`Lenovo EasyCamera`)
- **Playback Devices:** `[0] Speakers (Realtek High Definiti`
- **Capture (Microphone) Devices:** `[]` (**None attached** — `NOT_RUN_NO_MIC_DEVICE`)

## 2. Classified Measurements

| Component / Flow | Classification | Measured Result |
|---|---|---|
| **Camera (`Lenovo EasyCamera`, idx 0)** | `real_hardware_camera` | Startup `1948.31 ms`, first frame `31.73 ms` (`10775` bytes), verified shutdown `361.82 ms` (`OFF`) |
| **Microphone Capture** | `hardware_not_present_NOT_RUN` | `NOT_RUN_NO_MIC_DEVICE` (`waveInGetNumDevs() == 0`) |
| **Silero VAD** | `recorded_audio_and_synthetic_silence` | Silence `7.23 ms` (`62.3 MiB`), EN speech `17.17 ms` (`62.4 MiB`, `66` chunks) |
| **STT (EN)** | `recorded_audio` | `faster_whisper_tiny_int8`: `1.694 s`, `157.7 MiB`, `degraded_local=false` |
| **STT (HI)** | `recorded_audio` | `vosk_small_hi_0.22`: `1.885 s`, `199.0 MiB`, `degraded_local=false` |
| **STT (Hinglish)** | `recorded_audio` | `whisper_cpp_tiny`: `20.316 s`, `188.0 MiB`, `degraded_local=true` |
| **Speaker ID (Mel-scale + Vault)** | `recorded_audio_persistent_dpapi_vault` | Enroll `894.86 ms`; same `1.0` (`85.21 ms`, `94.4 MiB`); trimmed `0.9623` (`70.11 ms`); `michael=0.0936`, `daniel=0.0088`, `hi_alpha=0.3595` (`unknown`) |
| **Piper EN TTS + Real Playback** | `real_hardware_speaker` | Synthesis `4.465 s` (`149664` bytes), played `3.418 s` (`playback_status="played"`) |
| **Hindi Local TTS** | `local_capability_check` | `status="unsupported_language"` |
| **Active Mid-Playback Barge-In** | `real_hardware_speaker` | `waveOutReset` stop latency `15.8 ms`, `playback_result="interrupted"` after `0.016 s` |
| **BiometricVault (DPAPI + AES-256-GCM)** | `real_crypto_subprocess` | Enroll `264.6 ms`, decrypt `183.7 ms` |
| **Vision Pipeline (2-face + 478 lm)** | `synthetic_two_person_composite_from_real_photos` | `342.48 ms`, `232.7 MiB`, `["matched", "unknown"]`; low-light (`46.2` luma) -> `["uncertain", "unknown"]` |
| **Multimodal CentralBrain** | `local_central_brain_with_structured_context` | `9245.36 ms`, `qwen2_5_1_5b_instruct`, `context_sent_to_brain=true` |
