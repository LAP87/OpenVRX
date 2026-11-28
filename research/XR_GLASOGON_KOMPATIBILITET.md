# XR glasses for analog FPV: compatibility (2026-10-01)

Raw sources are under `research/raw/xr/` (Reddit via OpenCLI and XREAL documentation). User reports below are not measurements unless explicitly stated.

## Findings

1. **Plan to feed glasses 1080p60.** Three independent reports say 720p did not work: VITURE Pro XR showed a rainbow screen; XREAL XBX showed no signal; and a VITURE user in an intofpv thread said 720p was absent from EDID.
2. **Avoid assuming 50 Hz support.** XREAL's developer-mode table lists only 60/72/90/120 Hz for all models. External 50 Hz input is unconfirmed either way. Start with an NTSC analog camera or a converter that outputs 1080p60 regardless of source.
3. **Reported HDMI-to-USB-C chain latency:** one user reports 45–55 ms at 1080p60 (VITURE Pro XR + Caddx Ascent VRX + a similar HDMI adapter); an intofpv user reports about 60 ms (VITURE with a digital HD source). A comment repeats “20–50+ ms extra” from a YouTuber. None describes a measurement method. These reports are near the project's ~50 ms target; measure the actual chain.
4. **Analog video has been used in practice.** A user connected a Skyzone M5 monitor video output through an approximately €5 AV-to-HDMI converter (reported 2026-10-01) to XR glasses and noticed no latency. They needed Skyzone mix mode because switch mode lost the picture at startup, supporting the relevance of mixing here.

## XREAL models (manufacturer table)

| Model | Weight | Resolution per eye | FOV | Refresh rates |
|---|---:|---|---:|---|
| Air | ~77 g | 1920×1080 | 46° | 60, 72 Hz |
| Air 2 | ~72 g | 1920×1080 | 46° | 60, 72, 90, 120 Hz |
| **Air 2 Pro** | ~75 g | 1920×1080 | 46° | 60, 72, 90, 120 Hz |
| Air 2 Ultra | ~80 g | 1920×1080 | 52° | 60, 72, 90, 120 Hz |
| One | 82 g | 1920×1080 | 50° | 60, 72, 90, 120 Hz |
| One Pro | 87 g | 1920×1080 | 57° | 60, 72, 90, 120 Hz |
| 1S | 82 g | 1920×1200 | 52° | 60, 72, 90, 120 Hz |

Source: [XREAL device specifications](https://docs.xreal.com/XREALDevices/XREAL%20Glasses). XREAL says One-series devices with HDMI can connect through an HDMI-to-USB-C adapter; the glasses require DisplayPort and 5 V/1 A and have no built-in battery.

## Power, ergonomics, and experiment 1

The glasses are USB-C powered with no battery. The Guermok adapter on the purchase list has a separate 5 V port (1–1.5 A) that must be connected. One intofpv user found USB-C PD power limiting with a small power bank.

User reports describe the glasses as light, bright, and colorful; the black light shield handles ambient light. When the drone is near and low in the field of view, one user had to concentrate not to focus beyond the image. Air 2 Pro's 46° FOV is narrower than typical FPV goggles; One Pro is 57°.

Suggested experiment 1 device: used **XREAL Air 2 Pro (SEK 2,800, price observed 2026-10-01)**; manufacturer confirms 60 Hz, and it was the lightest/cheapest option considered. Set the converter to **1080p60**, first test with the camera in NTSC. If 46° feels narrow, consider One Pro later.

Measure in the experiment: end-to-end latency (SpeedyBee → CVBS-to-HDMI module → adapter → Air 2 Pro); what the glasses show on converter sync loss (black, blue, or frozen); and whether Air 2 Pro accepts 1080p50 in PAL mode.
