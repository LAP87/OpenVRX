# Integration review, October 6

The review adopted Fable’s Core, Puck and hub revisions as the integration baseline. The field buffer now had four slots, and Core included a revised mixer, minimum genlock frame period, decoder retry and SDRAM memory test. Three independent simulations still showed invalid video or status making it through. This pass fixed build and test infrastructure. All results below are from software or design tools.

## Revisions and verification

| Repository or branch | Revision at review | What ran |
|---|---|---|
| Core baseline | `e5585bab98343fa2289d7a8165752b1e7206b54a` | Full suite, 280 passes and four failures in 32 min 56 s. A 141-byte fixture path exceeded a 128-byte register in four testbenches. |
| Puck baseline | `17cdbea713c32d0b44e4fb410eb9900eb82760ac` | Originally pinned Core `f02a98e5d3ebd75ae69dee32170db89d806b5cad`. Updated to `6a61a17`. One contract test passed. Isolated schematic export had 114 parts, 83 nets, zero ERC errors or warnings. The generator reported missing footprint libraries and a netlist root-tag warning. |
| Hub baseline | `1c57184372ad869073b15911c69896bd4a64afd9` | Work plan and [overnight assignments](../../NATTPASS_2026-10-06.md). |
| Core noise / multibyte I²C / formal | `a6640b003fc950e9cb89eed8d06dd72712a6da38` / `013300aba631d7d85da1c3af2d8d12d87f2fa05c` / `53e5ab2da0002ee19d4b8160f46590e6628b1c3f` | 9, 12 and 1 targeted tests passed, respectively. These branches were separate. |
| Core IO register experiment | `215ee5ecb43beb6559156d6c5125121d9e88ea1b` | Read for context. Predates later BUF/LOW fixes. |
| Integrated Core | `6a61a17647fe47d483c7bac53a6437e869ed589d` | Five targeted path tests and 25 build/pull checks passed. Pytest collected 308 cases. Only the baseline above had a full-suite run in this review. |

Core `e6bf0a9` added long-path regression coverage and explicit failures for unreadable vector files. Core `6a61a17` froze input files before compilation, isolated each build, checked final routing timing and published the bitstream last. A lock serialised builds sharing a directory. Tool-double tests exercised failures, stale artifacts and sources changed then restored mid-build. These two commits changed infrastructure only. Fable’s genlock fix independently produced frame lengths 168, 168, 168 and 266 cycles after reset, above the scaled minimum of 154.

Two fresh builds used Apicula 0.32, nextpnr 0.11.1.0.post826 and Yosys 0.69.0.0.post1233. The 75 MHz requirement passed in both. [Manifests, logs and version snapshot](evidence/README.md).

| Variant | Final Fmax | Bitstream SHA-256 |
|---|---|---|
| `m0_testpattern` | Pixel 146.41 MHz, 27 MHz domain 350.75 MHz | `63ff3c7ee2f7e4114eaba826a728e0b412c16826c696cc93d773621cd2635c44` |
| `m2a_memtest_phase12` | SDRAM 82.93 MHz | `6dff3616c7c120abdcbd9908dcc48dbed488ececf29c6a1570f921c2b6a04711` |

## Three open defects at this revision

1. **F1. A short active line was published as healthy.** After four full lines, a late SAV left 359 words with correct EAV spacing (1716 bytes) and clean XY. The ring slot retained `20802080` from its previous occupant. Core `1a1e5c7` rejected that line, and both revisions accepted the complete controls. Require a complete contiguous payload for publication. Cover short, missing and duplicate words across ring reuse.
2. **F2. A later ACK hid an earlier status-read NACK.** After a successful poll, a NACK at 0x88 followed by ACKs at 0x89/0x03 left `status_valid=1 dev_err=0 status=000e`. This used the real controller and a completion stub. Publish validity atomically for a whole poll. Cover each register failing separately, subsequent recovery and reinitialisation.
3. **F3. An absent first line was read from unwritten memory.** With no valid fallback in `fb_sdram.v`, removing line 0 of field 1 generated unknown line-buffer words while `have_video=1` in both real-time modes. Five scaled 12-line fields with all lines present produced none. SDRAM protocol checks passed in both cases. Specify a defined fallback or hold video inactive and check visible data independently of the shared reference model.

Two integration cases remained open. During a LOW clock-domain crossing, a 3-line payload arrived as 2 when the next field changed the source value before reception. A gap of 20 SDRAM cycles restored 3. The formal branch assumed a 16-cycle hold. On I²C, permanently held-low SCL left `busy=1` with no completion after 2,000 cycles. Releasing SCL allowed a NACK transaction to finish.

The industrial TVP5150AM1IPBSR was listed active and specified for −40 to +85 °C in TQFP-32 at review time. Footprints, thermal protection, ESD and physical SDRAM timing remained bench/layout questions. The owner had a Moneagle and had ordered the Tang and camera/VTX. The proposed sequence was M0, probe, SDRAM memory test, one decoder, then two. [TI part record](https://www.ti.com/quality-reliability-packaging-download/es-mx/report?opn=TVP5150AM1IPBSR) · [Datasheet](https://www.ti.com/lit/gpn/tvp5150am1).

The review prioritised line completeness, valid fallback and atomic polls before merging the separate feature branches and closing the CDC/I²C conditions. The [historical reproduction runner](repro/README.md) returns success when it reproduces the recorded failures and controls.
