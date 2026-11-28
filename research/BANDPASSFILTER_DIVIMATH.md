# Divimath 5–6 GHz SMA band-pass filter (lead, 2026-10-01)

Sources: [Mads Tech review (YouTube, 2026-10-01)](https://www.youtube.com/watch?v=zfn4LiLCPos) and [Divimath product page](https://www.divimath.com/products/divimath-sma-bandpass-filter-5-6ghz). The reviewer disclosed that Divimath supplied the filters free of charge.

## Specifications reported

| Item | Value | Source / qualification |
|---|---|---|
| Price | $39.99 for four ($10 each; about SEK 401 per pack) | Divimath, checked 2026-10-01 |
| Passband | 5–6 GHz | Divimath |
| Passband loss | About 0.5–0.75 dB over 5.3–5.95 GHz; developer average 0.65 dB; stated maximum 1.5–1.7 dB | Divimath and review |
| Out-of-band rejection | 26 dB at 2.4 GHz; at least 39 dB at 1.25 GHz | Review, based on manufacturer data and partly shown on a spectrum analyzer |
| Installation | SMA inline between antenna and receiver; Divimath recommends a 90° adapter | Divimath |
| Origin | Thailand; NDAA-compliant | Divimath |

The filter can help prevent receiver front-end desensitization from strong signals **outside** 5.8 GHz, such as a nearby high-power 868/900 MHz or 2.4 GHz radio, 2.4 GHz Wi-Fi, or cellular sites. It does not reject interference **inside** the 5.8 GHz band (5 GHz Wi-Fi, other pilots, or wireless cameras). The trade-off is about 0.65 dB passband loss, a small reduction in link margin; the manufacturer suggests a higher-gain antenna if that becomes noticeable.

## Relevance to OpenVRX

- Optional for Experiment 1: if the owner's radio (Jumper Bumblebee; ELRS power and band are not documented here) is operated at high power near the receiver, or in dense Wi-Fi, two filters (one per SpeedyBee antenna) could make a mixer A/B comparison clearer. Compare the same flight with and without filters.
- If building a custom RF front end, the result supports considering a band-pass (ceramic/SAW) filter at each receiver input. Low-cost RX5808 modules have limited selectivity; that general hobby claim was not independently verified in this note.
- Shipping and Swedish VAT from Divimath were not checked.
