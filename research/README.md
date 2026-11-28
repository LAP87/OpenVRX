# Underlag i `research/`

En rad per fil: datum, ämne, om den gäller, och vilket beslut eller vilken uppgift den matar. Anteckningarna själva ändras inte; när något i dem har ersatts står det här. Besluten finns i [`docs/BESLUT_2026-10-12.md`](../docs/BESLUT_2026-10-12.md) (numrerade), uppgifterna i arbetsplanerna under `docs/`. Registret gäller 2026-11-28.

"Rensad 2026-10-12" betyder att butiker, butikslänkar och odaterade priser togs bort enligt inköpsregeln (uppgift 8b), inget annat. Status: **gällande**, **delvis ersatt** (vad), **ersatt av** (vad), **historisk** (sparad som underlag, inget att göra).

## Anteckningar

| Fil | Datum | Ämne | Status | Matar |
|---|---|---|---|---|
| [MOTTAGARE_BILLIGA_2026-11-28.md](MOTTAGARE_BILLIGA_2026-11-28.md) | 2026-11-28 | Billiga 5,8 GHz-mottagare när RX5808 är slut: ESP32-C5-WROOM-1U ~4,31 USD på LCSC (lager), XIAO 6,90 USD, RC832-klass ~21–29 USD (men innehåller utgående RTC6715), RTL8852BE 25–45 USD (bänk), SDR 149+ USD; ingen ny AV-mottagar-IC finns; C5 är billigast i nyproduktion | gällande | uppgift 73; rad 9/66/72; rev B-mottagarvalet |
| [TRIVERSITY_IQFUSION_2026-11-28.md](TRIVERSITY_IQFUSION_2026-11-28.md) | 2026-11-28 | Twotoz/triversity (3× ESP32-C5, IQ-fusion före demod i Tang Nano 20K, GPL-3.0): arkitektur, deras simulerade C/N-vinster, kortstatus; vad det betyder för digital B omgång 2; ingen kod får in (beslut 3) | gällande | uppgift 72; rad 9/66 |
| [RX5808_TILLGANG_2026-11-28.md](RX5808_TILLGANG_2026-11-28.md) | 2026-11-28 | RX5808 ej fåbar: återbetald beställning, sekundärmarknad kvar, RichWave har bara RTC6715 i bandet; rev A:s RX5808 ej beställbar, rev B = C5-moduler | gällande | uppgift 32; rad 9/66; rev A/B-valet |
| [C5VRX_EKOSYSTEM_2026-11-02.md](C5VRX_EKOSYSTEM_2026-11-02.md) | 2026-11-02 | Uppföljning: Twotoz PR #297/v5.0.573 (Clock Pin D10, bit 2 till D3, 7/8 bitar struket); zubon2003/c5-fpga-hdmi (4+4-bitars IQ i 80 MHz in i Tang Primer 25K, PLL-demod, färg, 720p med SDRAM-fältlager; GPL-3), JulienChagnon/OpenVRX (PC-avkodning via FX2, samma namn som navet), ESPsoup, ESP-VRX med färg; vad det betyder för rad 66–69 | gällande | uppgift 65–69, namnfrågan |
| [C5VRX_EKOSYSTEM_2026-10-24.md](C5VRX_EKOSYSTEM_2026-10-24.md) | 2026-10-24 | Vad andra gjort runt C5VRX: zerowidths 7+7-bitars IQ-tap till en ESP32-P4 (synklås 97 % vid C/N 3–5 dB), vrx-bridge (samma busstap som uppgift 64 i programvara, 22 av 64 koder använda), OpenPocket, upphovsmannens egna räckviddsärenden; förslag: mottagargräns C (IQ in i FPGA:n) som uppgift 67 | gällande | uppgift 64–67, beslut 9, ärendet Twotoz/C5VRX#256 |
| [C5VRX_8BIT_HARDVARA_2026-10-24.md](C5VRX_8BIT_HARDVARA_2026-10-24.md) | 2026-10-24 | ESP32-C5-kort med stift för 8-bitars videobuss, sampelklocka och bredare IQ: stiftbudget, WROOM-1U-modul på eget kort, DevKitC-1 för bänken, firmwarens stifttabeller | gällande | uppgift 66 (rev B-riktning), GitHub-ärendet till C5VRX |
| [DEKODRAR_KUNSKAPSUNDERLAG_2026-09-30.md](DEKODRAR_KUNSKAPSUNDERLAG_2026-09-30.md) | 2026-09-30, rensad 2026-10-12 | Dekoderval för rev A, FPV-förebilder, latensmål 50 ms | delvis ersatt: GPL-projekten som kodkälla (beslut 3, 2026-10-12: aldrig GPL-kod) | dekoder och ingångssteg på rev A; latensmålet |
| [BANDPASSFILTER_DIVIMATH.md](BANDPASSFILTER_DIVIMATH.md) | 2026-10-01, rensad 2026-10-12 | SMA-bandpassfilter 5–6 GHz: data, vad det dämpar | historisk (försöket det var tänkt för finns inte i någon plan; filterfrågan förs vidare i RF-underlaget, åtgärd 6) | RF_DIVERSITY, avsnitt 5 |
| [MONEAGLE_TEARDOWN.md](MONEAGLE_TEARDOWN.md) | 2026-10-01 | Moneagles insida enligt en isärtagning från 2020, avtappning av BT.656 | delvis ersatt: avtappningen, av egna dekodermoduler (`docs/handoff/2026-10-06/AUDIT.md`, avsnitt 7 punkt 5) | M1/M2 med Moneagle; MATPROTOKOLL blad 5 |
| [MOTTAGARE_ALTERNATIV.md](MOTTAGARE_ALTERNATIV.md) | 2026-10-01, rensad 2026-10-12 | Analoga mottagare som mixar, goggles med HDMI-ingång, med daterade priser | historisk (köpunderlag från oktobers första dagar) | DEKODER_OCH_SYNK avsnitt 1; MATPROTOKOLL blad 15 |
| [XR_GLASOGON_KOMPATIBILITET.md](XR_GLASOGON_KOMPATIBILITET.md) | 2026-10-01, rensad 2026-10-12 | XR-glasögon och analog FPV: 720p, 50 Hz, latensrapporter | ersatt av [GOGGLES_OCH_XR_2026-10-12.md](GOGGLES_OCH_XR_2026-10-12.md) och [UTGANG_1080P_2026-10.md](UTGANG_1080P_2026-10.md) | beslut 6; granskningen 2026-10-05 |
| [ALTERNATIVA_VAGAR_2026-10-02.md](ALTERNATIVA_VAGAR_2026-10-02.md) | 2026-10-02, rensad 2026-10-12 | Hela vägar från mottagare till ögonen, utbytbara block | delvis ersatt: HDMI-blocket och 1080p-provet, av UTGANG_1080P och beslut 6 (1080p senare, M0 i 720p60 först) | rev A som dekoderkort; uppgift 12 |
| [C5VRX_OCH_OPENDRONE_2026-10-03.md](C5VRX_OCH_OPENDRONE_2026-10-03.md) | 2026-10-03 | ESP32-C5 som analog mottagare (C5VRX); OpenDrone-hw | delvis ersatt: licensstycket (beslut 3) | beslut 3; regeln om 5,8 GHz-antenn i AGENTS.md |
| [CVBS2HDMI_2026-10-04.md](CVBS2HDMI_2026-10-04.md) | 2026-10-04 | otanl/CVBS2HDMI på Tang Nano 20K; vår kod kontrollerad mot dess fällor | historisk (åtgärderna gjordes 2026-10-04) | reglerna om `signed` och LVDS-banken i AGENTS.md |
| [DEKODER_OCH_SYNK_ROBUSTHET_2026-10-05.md](DEKODER_OCH_SYNK_ROBUSTHET_2026-10-05.md) | 2026-10-05, rensad 2026-10-12 | Dekoder vid svag signal, döljning av dåliga rader, svänghjulstidbas | gällande (svänghjulet är öppet) | Fas 7 och Nästa steg 3, 4 och 6 i ARBETSPLAN_2026-10-05; MATPROTOKOLL blad 13 |
| [RF_DIVERSITY_OCH_EGENSTORNING_2026-10-05.md](RF_DIVERSITY_OCH_EGENSTORNING_2026-10-05.md) | 2026-10-05, tillägg 2026-10-17 | RX5808, diversity per rad, kvalitetssignal per rad, egenstörning, antennhöjd; tillägget: Bardwells klipp om RX5808-modulens brist och ESP32-C5 som mottagare | delvis ersatt: RSSI per rad via SPI-ADC, av beslut 7 (I2C-ADC i fälttakt på rev A, radtakt först på rev B); kretsarna i de dyra mottagarna (avsnitt 1, "Alternativ") av MOTTAGARKRETSAR_2026-10 | brusmåttet; Nästa steg 5 och 9; MATPROTOKOLL blad 11; livscykelrisken i Pucks `design/rev_a/LIFECYCLE.md` |
| [UTGANG_OCH_LATENS_2026-10-05.md](UTGANG_OCH_LATENS_2026-10-05.md) | 2026-10-05 | Buffring, `LOW`-timing, deinterlacing och skalning, sändare för 1080p | delvis ersatt: avsnitt 3 av UTGANG_1080P; den varierande raden avgjord i uppgift 11 (efter vsync som standard); 1080p-provet av beslut 6 | Fas 5; uppgift 9, 11 och 12 |
| [GOGGLES_OCH_XR_2026-10-12.md](GOGGLES_OCH_XR_2026-10-12.md) | 2026-10-12 | Skärmar och glasögon med HDMI-ingång: signalregler, testplan i fem steg | delvis ersatt: "utgången bara DVI" och "radens plats olöst" (uppgift 10 och 11, Core 9164d12 och 46a1e4f); köpförslaget obesvarat | uppgift 7, 10, 11, 12; MATPROTOKOLL blad 16; hemmaplanen punkt 3 och 5–9 |
| [RX5808_PRO_DIVERSITY_2026-10-13.md](RX5808_PRO_DIVERSITY_2026-10-13.md) | 2026-10-13 | rx5808-pro-diversity och FENIX: RSSI-kalibrering, skanning, byte i radtakt | gällande | beslut 7; uppgift 13–15 |
| [UTGANG_1080P_2026-10.md](UTGANG_1080P_2026-10.md) | 2026-10-13 | Tre vägar till 1080p60 och vad som måste mätas för var och en | gällande | beslut 6; uppgift 12 |
| [MOTTAGARKRETSAR_2026-10.md](MOTTAGARKRETSAR_2026-10.md) | 2026-10-17 | Mottagarkretsen i HDZero, SteadyView, rapidFIRE, Fusion och Fat Shark Scout, belagd med FCC, tillverkarens dokument, källkod och foton; RichWaves mottagarlista | gällande | uppgift 30; valet av mottagare för rev B |
| [SDR_5G8_MOTTAGNING_2026-10-19.md](SDR_5G8_MOTTAGNING_2026-10-19.md) | 2026-10-19 | SDR-kort med AD9361/AD9364 för ett prov av 5,8 GHz analog video på datorn: plattformar, bandbredd, programvara; priser daterade | gällande | ägarens fråga 2026-10-19 om AD-kretsar; rådets P5 (väntar) |
| [C5VRX_8BIT_HARDVARA_2026-10-24.md](C5VRX_8BIT_HARDVARA_2026-10-24.md) | 2026-10-24 | ESP32-C5-hårdvara för en digital C5VRX-väg med 8 bitar | gällande | uppgift 66, rev B-planen |
| [C5VRX_EKOSYSTEM_2026-10-24.md](C5VRX_EKOSYSTEM_2026-10-24.md) | 2026-10-24 | C5VRX-ekosystemet: zerowidth/P4USB, vrx-bridge, OpenPocket, modellresultat | gällande | uppgift 64, 67, mottagargräns C |
| [KOMPONENT_OCH_ARKITEKTUR_ALTERNATIV_2026-10-24.md](KOMPONENT_OCH_ARKITEKTUR_ALTERNATIV_2026-10-24.md) | 2026-10-24 | Omfattande komponent- och arkitekturkatalog: RF, avkodare, FPGA/SoC, HDMI, XR och matning | gällande | rev B-arkitektur, display- och mottagarval |

## Komponentregistret och råunderlag

| Fil | Datum | Ämne | Status | Matar |
|---|---|---|---|---|
| [komponentregister/README.md](komponentregister/README.md) | 2026-10-06, uppdaterad 2026-11-28 | Läsvy över 315 poster (komponenter, projekt, gränssnitt) och rev A-BOM:ens positioner | delvis ersatt: BOM-delen gäller 114 positioner; rev A har 126 delar efter beslut 5 och 7 | — |
| [komponentregister/components.csv](komponentregister/components.csv) | 2026-10-06, uppdaterad 2026-11-28 | Registret: MPN, livscykel, källa, nästa kontroll | delvis ersatt: som README.md (ADS1115 och den andra ESD-klampen saknas) | — |
| [komponentregister/sources.csv](komponentregister/sources.csv) | 2026-10-06, uppdaterad 2026-11-28 | 31 källor med version, läsdatum och SHA-256 | gällande (varje rad gäller sin version) | — |
| [komponentregister/render.py](komponentregister/render.py) | 2026-10-06, uppdaterad 2026-10-08 | Skriver README.md ur CSV-filerna; `--check` kontrollerar | gällande | — |
| [raw/goggles_2026-10-12/](raw/goggles_2026-10-12/) (fyra filer, engelska) | 2026-10-12 | Råunderlag till GOGGLES_OCH_XR: bryggor och signalregler, goggles med HDMI-ingång, recensioner med priser från datumet, XR-glasögonens specifikationer | historisk (råunderlag) | GOGGLES_OCH_XR, regel 1–6 och rangordningen |

## Bevakningslista: externa utvecklare (tillagd 2026-11-28)

- **Twotoz** — C5VRX (P008, SRC31) och triversity (P032, SRC29). Nya C5VRX-releaser flera gånger i veckan; IQ-stift och busslayout ändras utan förvarning (ärende #263 bröt DIGIN-tappningen efter v5.0.464). Följ nya releaser innan C5VRX uppgraderas, och triversitys första körning på kort. Clock Pin D10 (40 MHz-klocka ut på D10, bit 2 till D3) och stöd för extern LNA är direkt relevanta för pucken.
- **zubon2003** — fpvdec (5G8atv-rf-hackrf-decoder), c5-fpga-hdmi (se C5VRX_EKOSYSTEM_2026-11-02), raspi4eyes (P033, SRC30), fpv-band-monitor-c5 och fpv-lcd. FPGA-demod på Tang Primer 25K och brusdetekteringen är de mest lärorika delarna för oss.

## Rader som ett senare beslut har ändrat

Anteckningarna är orörda; här är meningarna som inte längre gäller.

- DEKODRAR, rad 90, och C5VRX, rad 23: GPL-kod som startpunkt. Beslut 3: CERN-OHL-S-2.0, aldrig GPL-kod.
- DEKODRAR, rad 63: "standardtiming". Beslut 1 behåller `LOW` med 750/751 rader.
- ALTERNATIVA_VAGAR, rad 44, och UTGANG_OCH_LATENS, rad 18 och 20: 1080p till glasögonen först. Beslut 6: senare, M0 i 720p60 först.
- UTGANG_OCH_LATENS, rad 40: den varierande raden före vsync. Uppgift 11 gjorde placeringen valbar med raden efter vsync som standard.
- GOGGLES, rad 70: radens plats "olöst". Uppgift 11 gjorde den valbar (`WAIT_BEFORE_VSYNC`), så testbygget F8 går att göra.
- GOGGLES, regel 4 (rad 74) och testbygget F9: utgången utan AVI-infoframe. Uppgift 10 lade till `HDMI=1`.
- RF_DIVERSITY, rad 22 och 138: RSSI per rad via SPI-ADC. Beslut 7.
- CVBS2HDMI, rad 35: 1080p med bildbuffert. Core ger 720p (beslut 6).
- komponentregister/README.md, rad 5 och 25: 114 positioner och Tang Nano 20K "beställd". Rev A har 126 delar, och kortet finns hemma.

Hänvisningar i anteckningarna till `bom/`, `research/LT8618SX_INIT.md` och andra underkataloger i `research/raw/` än `goggles_2026-10-12` pekar på filer som inte finns i repot.
