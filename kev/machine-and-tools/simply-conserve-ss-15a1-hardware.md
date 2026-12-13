---
name: simply-conserve-ss-15a1-hardware
description: Verified hardware facts for Kev's SimplyConserve SS-15A1-WiFi-BLE
  smart socket (his unit is Tuya CB2S / Beken BK7231N, other runs T1-2S-NL /
  BK7238) and the open decision on how to control it locally
metadata:
  node_type: memory
  type: project
  originSessionId: sess_4157e4fc-89f4-4371-bd9a-3ea99282d3c3
---

Kev wants to control a SimplyConserve SS-15A1-WiFi-BLE smart socket (a garden light) with his own desktop app and never use the vendor app. Facts verified from public records on 2026-12-06, so they do not need re-research:

- Kev's own unit carries FCC ID 2ANDL-CB2S (he corrected this on 2026-12-06). Module is Tuya CB2S, Beken BK7231N, 2 MB flash, 256 KB RAM. Grantee is Hangzhou Tuya Information Technology Co., Ltd, equipment "Wi-Fi and Bluetooth Module", original grant 2021-05-08. So it is a Tuya white-label.
- A different unit of the same model (a Reddit poster's) carried FCC ID 2ANDL-T1-2S-NL, Tuya T1-2S-NL on a Beken BK7238, granted 2024-05-22. Production runs vary, so always read the label.
- Solder targets per Tuya CB2S datasheet (physical pin numbers on the module): pin 1 3V3, pin 3 GND, pin 5 RX1 (P10), pin 7 TX1 (P11), pin 10 CEN (reset). Other pins: 2 P6, 4 P7, 6 P8, 8 ADC (P23), 9 P24, 11 P26.
- Relay, LED and button pins are unknown for this plug. A public config for a different CB2S socket (gist by b-n) uses relay P26, LED P8 (inverted), button P11. Other board revisions in that thread used button P23 or P10. Verify before use.
- Toolchain support checked: LibreTiny has board code `cb2s` (FCC ID matches), ESPHome uses `bk72xx` with `board: cb2s`, OpenBeken lists BK7231N as supported.
- ltchiptool 4.15.0 installs on Kev's machine (Python 3.13, arm64 Debian) and its board list has `cb2s` plus the BK7231N family marked supported. Tested only as far as install and listing, never against hardware.
- Tuya Cloudcutter targets BK7231N, so it applies to Kev's unit in principle, but it has no device profile for this brand (searched 2026-12-06) and Tuya patched the SDK in Feb 2022, so a 2024 unit is a long shot. It does not cover the BK7238 variant at all. Not an option on stock firmware: talking to it over BLE (BLE is pairing only, goes dormant after activation).
- Stock firmware must bind to a Tuya cloud app account before first use (Tuya provisioning docs). No account-free activation on stock firmware.
- The app is `com.simplyconserve.smart` by AM Conservation Group. Reddit 403s from this machine, the Arctic Shift archive API works for threads.

**Why:** the vendor app demands email, location and WiFi password; Kev refuses. Open decision as of 2026-12-06: route A (open the plug, UART reflash with ESPHome or OpenBeken, zero cloud) versus route B (one-time throwaway Tuya account in a sandbox, pull local key, firewall the plug, tinytuya over LAN). I recommended A.

**How to apply:** start from this decision point instead of re-identifying the device. If A, ask for board photos to map relay, LED and button GPIOs before writing the YAML. If B, the local key extraction for a white-label app is unverified, try pairing in Smart Life first. Related: [[kev-prefers-local-first-software]].
