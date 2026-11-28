# Billiga 5,8 GHz-mottagare 2026-11-28: vad finns kvar när RX5808 är slut

Uppföljning av [RX5808_TILLGANG_2026-11-28.md](RX5808_TILLGANG_2026-11-28.md) — ägarens fråga 2026-11-28: finns det billigare RF-mottagare än RX5808? Allt läst 2026-11-28. Belägg: **[S]** sökutdrag/annonstext, **[T]** tillverkare, **[K]** kod/dokument, **[R]** eget resonemang. Butiker nämns inte (inköpsregeln); sök på modellnamn; pris bara med datum; LCSC C-nummer är tillåtna identifierare.

## Svaret i en rad

Det billigaste som går att köpa **i nyproduktion** är redan vår väg: ESP32-C5-modulen kostar ~4–7 USD hos auktoriserade kanaler och C5VRX-firmwaren är öppen. Allt annat billigt är gammalt lager runt den utgående RTC6715-kretsen, och allt annat nytt (SDR) kostar 150 USD och uppåt [R].

## Alternativen, billigast först

| Option | Vad det är | Pris 2026-11-28 | Tillgång 2026-11-28 | Passar OpenVRX? | Belägg |
|---|---|---|---|---|---|
| **ESP32-C5-WROOM-1U-N8R8** (modul, extern antenn) | Vår rev B-väg (rad 66): C5VRX-firmware, IQ/digital bus in i FPGA:n | från **4,31 USD**, lager (LCSC C51950748) | i produktion, lager | ja — huvudspåret (rad 9/66/72) | [S] LCSC-listing, [T] Espressif modulprogram |
| **ESP32-C5-WROOM-1-N16R8** (PCB-antenn) | samma, inbyggd antenn | från 4,47 USD, lager (LCSC C53054799) | i produktion | ja, om antennen räcker | [S] |
| **XIAO ESP32-C5** (bänkkort) | vad vi redan kör på bänken | 6,90 USD hos tillverkaren, "In Stock" | i produktion | bänk, inte produkt | [T] Seeed, [S] CNX 2026-01-16 (6,90 USD) |
| **ESP32-C5HF4** (bara SoC) | för eget kort | "ships today" (DigiKey) | i produktion | ja, mest kontroll | [S] DigiKey |
| **Färdiga AV-mottagare** (RC832-klass, 48 kanaler, AV-ut) | låda med RTC6715 inuti, AV ut till vår TVP5150 | ca 21–29 USD hos återförsäljare [S] | finns, men **innehåller den utgående kretsen** — gammalt lager, tar slut | nej som produkt (AV-väg, ingen digital bus); möjligen som bänkreferens | [S] annonser; [R] om kretsen, se nedan |
| **Diversity-goggles/monitorer** (EV800D-klass, "2× RX5808 PRO" enligt listning) | färdiga glasögon/monitor | ej inh. 2026-11-28 (tidigare ~80–150 USD) | finns, samma RTC6715-innehåll | nej | [S] |
| **RTL8852BE USB Wi-Fi-dongle** | 5,8 GHz Wi-Fi-krets som "SDR" via leverantörens LA-läge; vår uppgift 70 mätte NTSC-rader ur den (synk 4,7 µs, rad 63,55 µs, burst 3,58 MHz) | 25–45 USD för Wi-Fi 6-donglar [S] | i produktion | bänk/SBC-väg (uppgift 70), ej FPGA-direkt (USB-värd krävs) | [S] köparguide 2026; [K] OPI5_RTL8852BE_RESULTAT_2026-10-27.md |
| **SDR: ADALM-Pluto (AD9363), HackRF, Pluto+/NH7020 (AD9361)** | bredbandig SDR 70 MHz–6 GHz (Pluto "hackad"; AD9363 i original täcker 325 MHz–3,8 GHz) | Pluto 149–229 USD, HackRF 300+ USD [S] | i produktion | nej för produkten (pris, PC-klass); underlag för bänk: [SDR_5G8_MOTTAGNING_2026-10-19.md](SDR_5G8_MOTTAGNING_2026-10-19.md). RTL-SDR når inte 5,8 GHz [R] | [S] 2026-guider |
| **RX5808-modul / bara RTC6715** | den utgående vägen | 20–50 USD sekundärt 2026-10-21; bara mäklare för IC:n 2026-11-28 | **ej nyproduktion** | nej (rad 32, 2026-11-28) | [RX5808_TILLGANG_2026-11-28.md](RX5808_TILLGANG_2026-11-28.md) |

## Kretsläget (vad som finns att bygga på)

- RichWave har **bara RTC6715** som 5,8 GHz-mottagare [T, per MOTTAGARKRETSAR_2026-10.md 2026-10-17]. Sändarsidan RTC6705 är också slut "så gott som överallt" [S, forum 2026]; en köplista [S] rapporterar att RichWave-kretsen gått upp ~5× i pris och att "alla" analoga vTX delar samma krets.
- Enbart ett obelagt omnämnande av en "BGM2203, 5,8 GHz RF-transceiver" som möjlig ersättare [S, återförsäljarsida] — inget datablad kontrollerat, räknas som obelagt tills någon hittar ett [T].
- Ingen ny 5,8 GHz AV-FM-mottagar-IC från ADI/TI hittad [S]; "direct equivalents are rare" [S].
- ESP32-C5 är den enda Wi-Fi-kretsen med 5 GHz-radio som släppts öppet som mottagare (MODEM_DIAG); C6/C3/P4 har ingen 5,8 GHz-radio [R, K per C5VRX_EKOSYSTEM_2026-11-02.md].

## Slutsats [R]

1. Billigaste nya produktion = **ESP32-C5-modul ~4,31 USD (LCSC, lager 2026-11-28) + C5VRX + antenn** — vår rev B-väg är också den billigaste vägen, inte bara den enda. Ingen anledning att byta.
2. Näst billigast (RC832-klass ~21–29 USD) bygger på den utgående RTC6715 — kan användas som bänkreferens/AV-källa men inte som produktionskomponent.
3. RTL8852BE-dongle (25–45 USD) är andrahandsvalet för bänk/SBC (uppgift 70), inte för FPGA:n.
4. SDR (149 USD+) är mätredskap, inte produktkomponent.
5. Bevaka det obelagda BGM2203-spåret: om någon hittar datablad + lager vore en egen modul runt en riktig 5,8 GHz-krets ett komplement till C5-vägen — ägarens beslut om det ska utredas vidare.
