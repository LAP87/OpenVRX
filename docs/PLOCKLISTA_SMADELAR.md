# Bench small-parts picking list and identification

Parts needed beyond modules in [Bring-up materials](MATERIAL_UPPSTART.md) for M3–M6 on a breadboard. Quantities cover two decoders/receivers; pick a few extra. No vendors/prices. Measure borrowed parts before use.

## 1. Parts list

| Part | Value | Qty | Use / stage |
|---|---|---:|---|
| I²C pull-ups | 4.7 kΩ (2.2–4.7 kΩ works) | 3 + 2 spare | SCL, SDA_A, SDA_B to 3.3 V if modules lack pull-ups; inspect/measure. M3. |
| Decoder data series resistors | 33 Ω (22–47 Ω works) | 18 | Nine per decoder: D0–D7 + SCLK. Breadboard wires 10–20 cm can ring at 27 MHz; place at TVP module. Optional for first test; add if `tog` jumps or pixels corrupt. Rev A has R9–R16/R19. M3. |
| Button pull-ups | 10 kΩ | 2 + 2 spare | OK/NEXT buttons to 3.3 V unless FPGA pin file enables internal pull-up. M6. |
| RSSI pull-downs | 100 kΩ | 2 | Optional bench multimeter check before rev A; holds 0 V without receiver. M4. |
| Ceramic decoupling | 100 nF | 10 | Near module supplies: two TVP, two RX5808, OLED, DC/DC outputs. M3. |
| Electrolytic/tantalum | 10 µF, ≥10 V | 4 | Near each receiver and decoder on 5 V/3.3 V rails; reduces cable-induced dips during RX5808 channel changes. M3. |
| Electrolytic | 100–220 µF, ≥10 V | 2 | DC/DC output LC filter. Needed when measuring snow/noise (M4). |
| Inductor or ferrite bead | 10–22 µH, ≥1 A; or bead 600 Ω @ 100 MHz | 2 | Series element for each receiver supply filter; place 100 µF and 100 nF after it. M4. |
| Jumper wires, female-female/female-male, 10–20 cm | — | 40 | Data, grounds, I²C, RESETB, RX5808 SPI, power. Keep short; 27 MHz does not tolerate 30 cm well. M3. |
| Straight 2.54 mm male header | 2×20 plus spare pieces | 2 | Tang J5/J6 if not fitted, and module connections. M0. |
| Heat-shrink/electrical tape | — | — | RX5808 pigtail joints and reset wire. M3. |
| Solder, flux, tweezers, magnifier | — | — | TVP reset wire (0.8 mm pitch) and RX5808 SPI mode modification. M3. |

**Priority if parts are scarce (2026-10-16):**

1. Required for M3: only 4.7 kΩ pull-ups, and only if the modules do not already have them.
2. Useful for M3/M4: 33 Ω data resistors if probe/image shows ringing; 10 µF near each receiver if channel switching causes a supply dip (decoder restarts and `ri` rises). Modules and DC/DC converters already have some decoupling; extra 100 nF is an improvement, not a requirement.
3. Needed only for M4/M6 noise measurements: supply LC filters. Until then power receivers from USB battery or bench supply to avoid switcher noise.

Salvaged capacitors may come from a power supply, motherboard, or LED driver. Check voltage marking (≥10 V) and reject bulged electrolytics. Replace an inductor with a ferrite bead or about ten turns on a ferrite core if needed; filter suppresses 50–500 kHz switching noise and tolerates wide variation.

Not listed: 75 Ω video termination (TVP module has its input network); series RX5808 SPI resistors (both sides are 3.3 V); RESETB pull-down (removed in rev A, Puck #1); ESD diodes (board only).

## 2. Identify resistors

**Four bands** (usually 5%): first two digits, third multiplier, fourth tolerance (gold). Read with gold on the right.

| Color | Digit | Multiplier |
|---|---:|---:|
| Black | 0 | ×1 |
| Brown | 1 | ×10 |
| Red | 2 | ×100 |
| Orange | 3 | ×1,000 |
| Yellow | 4 | ×10,000 |
| Green | 5 | ×100,000 |
| Blue | 6 | ×1,000,000 |
| Violet | 7 | ×10,000,000 |
| Gray | 8 | — |
| White | 9 | — |
| Gold | — | ×0.1; 5% tolerance when last |
| Silver | — | ×0.01; 10% tolerance when last |

**Five bands** (often blue body, 1%): three digits, multiplier, tolerance (brown = 1%). Put the tolerance band (often wider or spaced) on the right.

| Value | Four-band colors | Five-band colors |
|---|---|---|
| 33 Ω | orange, orange, black, gold | orange, orange, black, gold, brown |
| 1 kΩ | brown, black, red, gold | brown, black, black, brown, brown |
| 4.7 kΩ | yellow, violet, red, gold | yellow, violet, black, brown, brown |
| 10 kΩ | brown, black, orange, gold | brown, black, black, red, brown |
| 100 kΩ | brown, black, yellow, gold | brown, black, black, orange, brown |

Brown/red, orange/yellow, violet/blue can be hard to distinguish; measure the part. SMD codes: three digits = two digits plus zeros (`330`=33 Ω, `472`=4.7 kΩ, `103`=10 kΩ, `104`=100 kΩ); four digits = three digits plus zeros (`4701`=4.7 kΩ, `1002`=10 kΩ). `R` marks the decimal point (`4R7`=4.7 Ω); `0R`/`000` is a jumper. Small SMD parts may have no marking and must be measured.

## 3. Identify capacitors and inductors

- Ceramic/SMD capacitor codes are in pF: two digits plus zeros (`104`=100 nF, `106`=10 µF, `102`=1 nF, `221`=220 pF). Trailing letters may be tolerance (K=10%, J=5%, M=20%). Most SMD capacitors have no code.
- Electrolytics show value and voltage (e.g. `10µF 25V`). For polarized cans, short lead and stripe indicate negative. Tantalum stripe/plus indicates positive—the opposite marking convention from electrolytic stripe.
- Inductors can use three-digit µH codes (`100`=10 µH, `220`=22 µH). Unmarked green parts or coil-marked parts may be inductors. A meter shows near 0 Ω for an inductor and ferrite bead; inductance/current ratings need package information.
- Ferrite beads are often unmarked small cylinders or SMD blocks; a meter also reads near 0 Ω.

## 4. Measure before wiring

- Resistor: measure loose in Ω mode; within 5% of the band code is normal.
- Capacitor: use capacitance mode if available. Otherwise, check it is not shorted; resistance should rise toward open circuit. Old electrolytics may have lost capacitance.
- Inductor/bead: near 0 Ω. If indistinguishable from wire, check packaging/markings.
- Unknown-rated borrowed resistors: all listed values dissipate under 10 mW; 1/8 W or 1/4 W is sufficient.
