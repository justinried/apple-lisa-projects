# Vortex XL · Hardware results and sources

[Development history](HISTORY.md) · [Build index](README.md) · [Illustrated PDF](Vortex_XL_Development_History.pdf)

Justin Ried photographed the memory tests and three finished campaigns on December 20–21, 2026. The December 27 record adds two startup videos, a photograph of P09 during shutdown and two P10 reports. Dates are Pacific time. The 608 × 431 image files for 1.0 are captures from the software model.

## Reading the CRT reports

The reports display average frame rates in decimal, with the last digit indicating tenths. Scores, drone counts and most other counters appear in hexadecimal. Each link in the first table opens both report pages from one session.

| Physical run | Score field | Points | Drones down | Shields left | Active fps | Dropped ticks |
| --- | --- | --- | --- | --- | --- | --- |
| [P06](figures/p06-reports.jpg) | `300C` | 12,300 | 69 of 72 | 2 | 23.1 | 0 |
| [P07A](figures/p07a-reports.jpg) | `490C` | 18,700 | 106 of 108 | 1 | 24.9 | 0 |
| [P08 Easy](figures/p08-reports.jpg) | `477C` | 18,300 | 102 of 108 | 1 | 25.4 | 0 |

Each drone earned 100 points. Breaking four plates earned 1,200 points and destroying the core added 1,500. P06 had two guardians. P07A and P08 had three. In the P08 photograph, `DRONES DOWN` reads `66` in hexadecimal. That gives 102 drones × 100 points plus three guardians × 2,700 points, exactly 18,300.

A simulation tick represents 1/50 of a second of game time. Several ticks can pass between pictures. A zero dropped-tick count means the game retained its simulation time. The [P03B comparison](HISTORY.md#a-deliberately-bad-experiment) demonstrates how a low display rate can still feel sluggish. Active frame rates exclude flights, pauses, sector cards and replays. The guardian rates include each entrance and breakup.

## Two different memory tests

1. **[P06D1 survey](figures/p06d1-survey.jpg).** No page repeated its first 128 bytes perfectly. The survey estimated that all 16,384 KiB could fit under the proposed backup policy if the original fourteen banks were repacked too. It did not overwrite the fast RAM to test that prediction.
2. **[P06D2 full bank test](figures/p06d2-restore.jpg).** The packed copy used 207,132 bytes. Two test patterns verified across 128 banks. The final audit matched 16,777,216 original bytes, with 1,024 mapping tags restored. That backup size applied to this cold boot. The game checked the available space again at launch.

The P06, P07A and P08 reports use `01000000` for the restored byte count and `00000400` for the tags. These represent 16 MiB and 1,024 tags respectively. Full-memory operation depended on preserving the original contents, checking the mappings and completing restoration.

## Timing the two starts

The two videos begin at the Lisa boot menu. The table gives **positions in each recording** at the first whole-second sample showing a particular screen. Each transition falls between that sample and the preceding one. The time of the actual keypress is unknown. Comparing the same two pictures avoids counting time spent at the boot menu or deciding which difficulty to select.

| Visible on the CRT | P09 | P10 |
| --- | ---: | ---: |
| Interceptor over the landscape | 0:06 | 0:07 |
| Orbital menu preparing graphics | 2:39 | 0:11 |
| Easy, Normal and Hard available | 3:34 | 1:06 |
| Halo playfield with HUD | 3:40 | 1:11 |

The first interval fell from roughly 153 seconds to four. The second took roughly 55 seconds on both starts. The last interval includes the player’s response. The [first picture](figures/p09-interceptor.jpg) at 1:30 and [second picture](figures/p09-orbits.jpg) at 3:10 are stills from the P09 recording.

The P09 engineering comparison starts at payload entry with synthetic RAM. It gives 179.72 seconds for P08 and 83.75 for P09 at 16 MHz, excluding the drive, ROM and player. Those figures have different endpoints and inputs from the filmed sessions. The recordings locate the long wait in the memory and setup stage. They do not time each individual check.

Justin reported waiting well over a minute after requesting power-off on P09. [His photograph](figures/p09-audit.jpg) identifies the final byte audit. The still cannot establish the duration of that step alone.

## The two P10 reports

| Photograph | Sector | Score field | Points | Drones | Shields | Play fps | Warden | Leviathan | Orrery |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Rift](figures/p10-rift.jpg) | 3 | `1EDC` | 7,900 | `34` = 52 | 0 | 25.7 | 30.8 | — | — |
| [Umbra](figures/p10-umbra.jpg) | 4 | `4970` | 18,800 | `6B` = 107 | 6 | 26.0 | 33.9 | 21.8 | 22.7 |

The score checks are 52 × 100 + 2,700 = 7,900 and 107 × 100 + 3 × 2,700 = 18,800. Neither run dropped a simulation tick. Dashes indicate a guardian that the run never reached. Each report shows `FIRST ERROR` and `CLEANUP ERROR` at zero, `TAGS RESTORED` at `400` and `VECTORS VERIFIED` at `A`. The new `FAST MIB` field reads `10` in hexadecimal, or 16 MiB.

Both `PREP SEC` lines read 15.6 for the Orrery, 39.1 for hyperspace and 1.4 for launch. The first two measurements cover the second picture in the film. Launch happens after selection. None of these counters includes the earlier disk transfer, memory probe or engine unpacking.

**The meaning of a clean exit changed.** From P10 onward, the XL restores mappings and vectors. It cannot return the previous contents of fast RAM. Even a failed launch may overwrite them. P10 and 1.0 are cold-boot disk builds only.

## Where the hardware record ends

- **Real Macintosh XL.** Justin confirmed the first direct boot of P08 from the internal X/ProFile, supplied the P09 and P10 recordings, completed P10 and confirmed RC1. On RC1 he reported that both menu paths felt almost instantaneous and that shutdown worked from the farewell screen. His XLerator had 16 MiB and a 68882.
- **Software model.** The [16 MiB menu](figures/final-menu.png), [4 MiB menu](figures/final-compact.png), [loss](figures/final-loss.png), [farewell](figures/final-farewell.png) and [shutdown](figures/final-shutdown.png) are 1.0 Final previews. The 18,900 on the farewell screen is a scripted win. The smaller memory profiles and the 68000-only math path have no physical test in this record.
- **Release comparison.** The RC1 and Final kernel symbol tables match. Inside the 121,434-byte expanded kernel, 164 bytes differ, all within the packed menu. The menu’s changed pixel rows are 411–417 and the farewell card’s are 389–395, counting from zero. The two report headings also changed. The build regenerated offsets and checksums.
- **Final checks.** The release records cover 34 platform cases, 15 navigation cases, 12 mixed-memory campaigns and 19 disk-reader cases. A separate test carried the simulated disk handoff through two sessions and a front-switch command. All 640 flight buffers matched the P08 reference digest. Seven recorded returns to a prepared menu took 151,962–153,441 microseconds in the model. No physical duration is inferred from those samples.

## Records behind the chapters

These names identify the original development materials examined for the history. The project’s working archives are separate from this documentation.

| Evidence | What it establishes |
| --- | --- |
| P01–P05 flight notes and `PERFORMANCE.md` | Keyboard changes, simulation timing, visible effects, screen writes and the growing memory allocation. |
| `Vortex_XL_P03B_Test_Kit.zip` | Twelve modeled comparisons, including the deliberately overloaded run that dropped four ticks. |
| P04C source and validation archive and `Vortex_XL_Shooter_Comparison.gif` | Matching input for the hull-trail comparison. Justin confirmed the result on the CRT. |
| `Vortex_XL_P06_Memory_Lab.zip`, P06D1 and P06D2 engineering notes | The backup estimates, two address mappings and restoration checks. |
| P06 engineering notes and `Vortex_XL_P07_Sector_Lab.zip` | Replay timing, the sector introductions and the flight-packing experiment. |
| P07, P07A and P07B guides and recorded validation | Rift’s reinforcement spacing, pause-before-quit behavior and the change from three pulses to two. No separate physical P07B report was available. |
| `Vortex_XL_P08_Feasibility.md` | Observations from Justin’s P07A footage and the separate ring-rendering trial. |
| P08 `ENGINEERING.md`, `Build_Manifest.json`, `game/logic.s`, `game/guardian.inc` and `validation/reference/Platform_Validation_release.json` | Transfer size, memory layout, scoring and 22 recorded release cases, including scripted victories on each difficulty. |
| `Vortex_XL_P08_Direct_Boot_P01.zip` and `Engineering.md` | The original P08 payload, its 122 data blocks, boot reader and entry address. P01 here numbers the disk experiment. |
| P09 `README.md` and `evidence/Comparison.json` | Odyssey XL P16 loader, memory preservation, modeled startup comparison and matched P08 flight pixels. |
| P10 `README.md` and `FIRST_FLIGHT.txt` | Destructive probe, independent FPU check, live and cached hyperspace, shutdown and timing counters. |
| 1.0 `BASELINE_RC1.txt`, `FIRST_FLIGHT.txt`, `Build_Manifest.json` and `evidence/Comparison.log` | RC1 hardware confirmation, final controls, 154,112-byte payload in 301 blocks and label changes. |
| Final `evidence/` records | `Release.json`, `Returns.json`, `Mixed.json`, `Boot_tests.log`, `Handoff.log` and `Capture.log` contain the software results summarized above. |

The P08 combat illustrations are frames from the project’s highlights video. Justin photographed the final results but did not record the P08 Orrery fight. The two versions of the history distinguish those illustrations from his physical play tests.

### Archive checks

The original check covered 1,780 records in fifteen SHA-256 manifests through P08. The Sector Lab was reviewed separately. Each file listed in the nine additional manifests was checked against the SHA-256 digest in its archive. A file present in two packages counts once per manifest.

| Package | Disk entries | Source and validation entries |
| --- | ---: | ---: |
| P08 Direct Boot P01 | 11 | — |
| P09 | 3 | 156 |
| P10 | 6 | 190 |
| 1.0 RC1 | 2 | 492 |
| 1.0 Final | 6 | 503 |
| **Total** | **28** | **1,341** |

These checks establish file integrity for the archived copies. This history uses existing runs and adds no new hardware or emulator benchmark.

### Credits

Justin Ried directed the project and tested the game on his Macintosh XL. OpenAI’s ChatGPT helped with 68000 programming, artwork, speaker effects, tests and documentation. The release credits James MacPhail of Sigma Seven Systems Ltd. for the XLerator and thanks the LisaList2.com community. The X/ProFile headers and warning volume came through XProFile Utility Community P03F, based on MacPhail’s ProFile converter. The host tests used Karl Stenerud’s Musashi and John R. Hauser’s SoftFloat.

[Back to the history](HISTORY.md) · [Project credits and reuse](../ATTRIBUTION.md)
