# M0: the square stuck at the left edge

The owner saw the test-pattern square stick on the left while continuing to move vertically. The fault was reproduced in the original RTL. A separately corrected bench bitstream was written to flash, read back by the programmer, and confirmed by the owner after a power cycle: “Yes, it starts and keeps bouncing.”

## Cause

The original 11-bit x-position updated before the new direction took effect. At position 1, moving left made `1 - 3` wrap to 2046. Position and direction then alternated between `(1, left)` and `(2046, right)`, while vertical motion continued. The first wrap occurs at frame 778 from initial value 100 (about 13 seconds at nominal 60 fps); the time is calculated, not measured on the display.

This applies to the loaded M0 source from Core `bf05ac0`; the same motion block was present in reviewed Core `main` `8dff8d1`. The initial hardware observation confirmed the picture and motion at that moment, but did not catch the longer-run fault.

## Private fix and verification

The fix clamps position to the image boundary before reversing direction. X stays within 0–1216 and Y within 0–656, keeping the 64×64 square on-screen. Only the motion block in `gateware/top/m0_testpattern.v` changed; pins, clocks, DVI transmitter and other Core code were unchanged.

- A targeted Icarus simulation of the actual M0 top with clock, video-timing and transmitter stubs covered 5,000 frames plus 5,000 hold checks between frame pulses. It isolates motion; it does not simulate HDMI or the PLL.
- The original reproduced the wrap and remained at x=1/2046 (negative control). The candidate matched an independent integer model on every frame: six visits to each side, seven to the top and eight to the bottom, with no off-screen position.
- The first private reader stopped after the original simulation because it did not expect Icarus's extra `$finish` line. The helper and original trace are preserved; a separate continuation read that same trace and ran the not-yet-started candidate. The original native return code was not saved separately, so it is not reported as a separately acknowledged rc0. Candidate compile and run have saved rc0. The original simulation was not rerun.
- A new build from frozen `bf05ac0` plus the single patch took 46.503 s, rc0, with no warnings or retries. Seed 0, IOREG 0, HDMI 0, VINTERP 0. Final routed clocks were 150.13 MHz (pixel) and 310.27 MHz (27 MHz domain), both passing the 75 MHz build requirement.
- All 207 source files were checked against base Git blobs; only the motion block differed. The 50 manifest inputs and seven artifact hashes were checked. Generated pin constraints match the prior M0 build.
- SRAM load completed rc0; the owner confirmed continued bouncing. The corrected build was then written using openFPGALoader `-f --verify`, rc0, and confirmed to start and keep bouncing after USB power was removed and restored.

**Bitstream in flash:** SHA256 `dea73706130d512345e01d3ddc7b6d41d3e80b34144d3c568b33c26bcfc25fd3`, 842,822 bytes. Base source `bf05ac0feed58c3295949a6f3b4ee55c886cd1e2`, tree `49923a6dda3c8f3466eff76ddaa7d835f1785c1d`, plus motion patch SHA256 `0f37bb90f9066afceb66d54d37f9b95f59329d14b8f56c96376d10581866a18d`.

This remains a **private bench build**, not a new Core `main` revision. No Core commit or merge was made; port the patch and targeted regression into a separate Core task and follow its review requirements. No full suite was rerun. Original sources, builds and traces were preserved.

Original, patch, testbench, traces, build manifest, programming logs and owner confirmation are in the private `private/notes/bench_home_2026-10-20/m0-motion/` record. The SDRAM result remains unresolved because its UART log was unreadable; this fix did not test TVP, RF or the receiver chain.
