# Triversity (Twotoz, skapat 2026-11-20): tre C5:er med IQ-fusion i FPGA:n före demod — underlag för digital B omgång 2

Underlag till uppgift 72 i [docs/ARBETSPLAN.md](../docs/ARBETSPLAN.md) (beslut 2026-11-28: omgång 2 av digital B går mot IQ-fusion) och till rad 9/66 (rev B). Allt läst 2026-11-28 i [Twotoz/triversity](https://github.com/Twotoz/triversity) — "en officiell C5VRX-version" — dess README, `fpga/rtl/`, `fpga/model/`, `c5/main/`; inget mätt av oss. Belägg: **[K]** deras kod eller dokument, **[S]** sökutdrag, **[R]** eget resonemang.

## Licens först

Triversity är **GPL-3.0-only** [K], och C5VRX `main` är GPL-3.0 [K, LICENSE läst 2026-11-28]. Våra repon är CERN-OHL-S-2.0 och beslut 3 (2026-10-12) säger aldrig GPL-kod. Regeln blir samma som för zubon2003 ([C5VRX_EKOSYSTEM_2026-11-02.md](C5VRX_EKOSYSTEM_2026-11-02.md) punkt 3): **ingen kod från triversity in i våra repon**. Algoritmerna är fria att återskapa med egen modell och egna test. Firmwareändringar går upstream som PR till C5VRX (företräde: vårt ärende #256 → deras PR #297 → release v5.0.573).

## Vad de byggt (läst 2026-11-28)

- Tre XIAO ESP32-C5 strömmar rå IQ (3 bitar I + 3 bitar Q vid 40 MS/s, de översta bitarna av MODEM_DIAG-lanen) plus sin PARLIO RX-klocka till en Tang Nano 20K: stift D1–D6 bär IQ, D0 klockan, D10 en UART-kanallänk [K, README "Wiring"]. C5 A är tidsmaster; knappar på A går in-band som markörer i IQ-strömmen.
- FPGA:n justerar B och C mot A (`fpga/rtl/rx/align_b.v`, `align_bc.v`): 64-sampelbuffer mellan klockdomänerna, justeringsmetrik |A·conj(B)| lågpassad (samma storhet som kombinerarens fasföljare), **hel sampeljustering räcker** (kombineraren tål ±1 sampel = 25 ns, ingen interpolator), acquire över 2048-sampelfönster, track på lag −1/0/+1; koherensgrind (normaliserad korrelation över ~1/8, ca −8 dB C/N per gren) — under grinden körs bara A [K].
- För-detektions-MRC (`fpga/rtl/rx/mrc3_core.v`, bitnivåmodell `fpga/model/mrc3_model.py`): per gren amplitudvikter från m2/m4-moment var 128:e sampel (tabeller G/ISQ), per extra gren en korsprodukt-fasföljare (x += cA·conj(ck) − x>>7, CORDIC-vinkel var 16:e sampel, rotera grenen med θ), z = Σ w·c, CORDIC-vinkel av z, dphi → 6-bitars kod via D32-R2-tabellen. **En** demodulator: "Rescue PLL" (PLL ur samma tabell, tröskelförlängning mot brus"klick") [K].
- Efter demod: synkseparation, NTSC/PAL-färg, OSD-meny, HQ-DVR (JPEG per fält till TF-kort), 800×480 LCD eller HDMI 720p [K, README].
- Deras siffror (deras host-simulering, README skriver "Simulation only"): 3 C5:er ger **+3,2…+8,3 dB C/N** mot en C5VRX (statiskt och fading 100/300 Hz, bildlås 50/90 %); bildbrus 5–6 dB lägre vid samma C/N; PLL mot grannskillnare i bildlås: 1 C5 vid −2 dB C/N 0,93 mot 0,04, 3 C5:er vid −4 dB 1,00 mot 0,38; på stark signal ~3 dB mjukare detalj (SINAD 9,5→6,9 dB vid 20 dB C/N) [K].
- Status och körningar: 7+ signerade releaser (v6–v42) med bitströmmar, C5-firmware och SHA256 per push, webbflashare, CI för C5 och FPGA [K]. Kortprov: PR #4 "Board bring-up fixes" mergead 2026-11-25; commitmeddelanden 2026-11-26/27 beskriver körningar på kortet (Tang Nano 20K, Sipeed 5"-LCD, en C5, NTSC-VTX: "picture stable through VTX on/off"; på kortet såg PLL ut att vinna över grannskillnaren). README:s statusrad "Nothing has run on a board yet" är inaktuell mot commit-historiken [R].
- Korsbevis för vår bit 2-fråga: deras kopplingstabell säger "avoid GPIO11 (D6) for timing-critical bits; only Q bit 1 uses it" [K] — samma padde (D6/GPIO11) vars bit vi mätt 25 ns sen i fångsterna 2026-10-27/28. v5.0.573 flyttade bit 2 till D3/GPIO7 och navets PR #7 (`tools/bench/pair_skew.py`) mäter om skevheten försvinner där. Pekar på padden, inte lanen [R].

## Vad vi redan har

- Core `gateware/model/iq_demod_ref.py` (uppgift 67/68): q-bitars IQ → vinkel av z[n]·conj(z[n−1]) → 6-bitars utskala, vår egen modell av samma kedja.
- `cvbs_capture` + `pair_align` (uppgift 71, Core `2b90f96`, 902 test grønna): allt efter demoduleringen.
- Core #27 (NTSC-färgdemodmodell på C5VRX:s nivåer), #28 (4+4-bitars IQ + amplitudgrindad PLL-grannskillnare i `iq_demod_ref.py`), #29 (**parad ström med brus σ2 tappar rader i `cvbs_capture_ref`** — fusionens mål: lyfta C/N innan `cvbs_capture` ser strömmen).
- Stiftbudget: på XIAO tar triversity D0–D6 + D10 (knappar D7–D9 på A). Rev B-planen (rad 66) använder WROOM-1U med 19 fria GPIO — plats för 4+4 bitar + klocka per modul [K, [C5VRX_8BIT_HARDVARA_2026-10-24.md](C5VRX_8BIT_HARDVARA_2026-10-24.md)]. zubon2003 kör redan 8 IQ-stift i 80 MHz på en patchad C5VRX v5.0.523, så radion kan det [K, C5VRX_EKOSYSTEM_2026-11-02.md].

## Förslag till omgång 2 (rad 72) [R]

1. Upstream till C5VRX: byggval "IQ på stift + klocka på stift" (PARLIO RX av MODEM_DIAG), samma mönster som Clock Pin D10 i #297 — 3+3 eller 4+4 bitar per modul.
2. Core: align (helsampel, korsproduktmetrik), MRC med per-gren fasföljare + amplitudvikter, en PLL-demod, sedan befintlig `cvbs_capture`/`pair_align`. Egen RTL + bitnivåmodell + negativa kontroller; ingen kopierad kod.
3. Mätning: vår `iq_demod_ref.py` mot deras `mrc3_model.py`-siffror vid samma C/N; bänk A/B — fusion mot dagens två separata digitala kanaler + radmix — med målet Core #29 (σ2-raderna) och lågt C/N-lås.
4. Öppen fråga: 3-bitars IQ-kvantisering mot vår 6-bitars composite-väg vid stark signal (deras PLL är ~3 dB mjukare vid 20 dB C/N [K]) — fusion bör kanske bara gå in under en tröskel, med composite-vägen kvar för stark signal [R].
