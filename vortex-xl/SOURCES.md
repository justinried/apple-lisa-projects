# Vortex XL · Hardware results and sources

[Development history](HISTORY.md) · [Build index](README.md) · [Illustrated PDF](Vortex_XL_Development_History.pdf)

The hardware results below come from eight photographs Justin Ried took on December 20–21, 2026, Pacific time. The monochrome gameplay illustrations come from the project’s scripted previews. The distinction matters most at the end of P08. The preview pilot scored 18,900. Justin’s run scored 18,300.

## Reading the CRT reports

The reports display average frame rates in decimal, with the last digit indicating tenths. Scores, drone counts and most other counters appear in hexadecimal. Each link opens the two report pages from one session. The PDF includes the full-resolution photographs.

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

The later game reports use `01000000` for the restored byte count and `00000400` for the tags. These represent 16 MiB and 1,024 tags respectively. Full-memory operation depended on preserving the original contents, checking the mappings and completing restoration.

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

The P08 combat illustrations are frames from the project’s highlights video. Justin photographed the final results but did not record the P08 Orrery fight. The two versions of the history distinguish those illustrations from his physical play tests.

The archive check covered 1,780 records in fifteen SHA-256 manifests. The Sector Lab was reviewed separately. The historical measurements reflect the recorded sessions and model runs. No new hardware or emulator benchmark was run for this publication.

[Back to the history](HISTORY.md)
