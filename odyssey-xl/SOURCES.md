# Odyssey XL · Hardware reports and source notes

[Development history](HISTORY.md) · [Build index](README.md) · [Illustrated PDF](Odyssey_XL_Development_History.pdf)

Justin Ried tested Odyssey on his Macintosh XL and photographed the CRT. The JPEGs here keep the full frame at reduced resolution, with camera metadata removed. The PNGs come from software previews and validation runs. The distinction matters most when reading a frame rate or deciding how a musical transition sounded.

## When the music stopped

The [LisaVox XL listening sessions](lisavox-xl/SOURCES.md) and the [P06D27 report](Odyssey_XL_LisaDAC.md) cover the player’s origins. For the following experiments, the letters after the build identify menu choices. Page numbers and checksums use hexadecimal. The P07Z timing rows are decimal milliseconds.

| Hardware photograph | What to look for |
| --- | --- |
| [P07X · T](figures/p07x-t.jpg) | Run 02, after E. About 443.69 seconds of audio. The next page was `4CFD`. The player reported `A1/00`. Neither execution marker changed, while the host could still read back its test writes. |
| [P07X · P](figures/p07x-p.jpg) | Run 01 on a fresh boot. The polling interval increased from 8,192 to 12,288 E clocks. All 35,540 pages played, with 9,098,240 samples and checksum `6712`. Both polling and run order differed. |
| [P07Y · P](figures/p07y-p.jpg) | Run 05 after 2, 2, 2 and 4 without rebooting. No injected stop. One unexpected stall, one successful recovery. The report records the waiting page `2A59`, restart base `2A56` and last-segment sum `EACB`. |
| [P07Z · 2](figures/p07z-2.jpg) and [4](figures/p07z-4.jpg) | One and three forced stops on the same boot. The [timing table](HISTORY.md#p07y-and-p07z--the-seventh-restart) separates the restart command, verification and gap between frames. A microphone would be needed to measure the audible interval independently. |

## Flights on the Macintosh XL

Each build name opens the corresponding photograph. Times are the whole seconds on the report converted to minutes and seconds. FPS values use Odyssey’s own clock and rounding. The flights differ in duration, route, user input and time spent in the belt. Treat these as individual observations.

| Build | Elapsed | Frames | FPS | Belt FPS | Verified restarts | Sum = expected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [P08](figures/p08.jpg) | 22:48 | 32,799 | 24.0 | — | 1 | `12B7` |
| [P09](figures/p09.jpg) | 2:23 | 3,484 | 24.2 | ~14.5 | 0 | `D642` |
| [P10](figures/p10.jpg) | 2:46 | 4,206 | 25.2 | 17.5 | 0 | `9927` |
| [P11](figures/p11.jpg) | 4:58 | 9,024 | 30.2 | 18.4 | 0 | `8AEE` |
| [P12](figures/p12.jpg) | 7:49 | 14,606 | 31.1 | 18.4 | 0 | `6694` |
| [P13](figures/p13.jpg) | 8:41 | 15,832 | 30.4 | 18.3 | 1 | `2CBF` |
| [P14 · first](figures/p14-short.jpg) | 6:28 | 11,582 | 29.9 | 17.4 | 3 | `CDFB` |
| [P14 · second](figures/p14-long.jpg) | 17:31 | 31,641 | 30.1 | 17.3 | 1 | `2F66` |
| [P15](figures/p15.jpg) | 6:51 | 11,490 | 28.0 | 17.4 | 1 | `9E86` |
| [P16](figures/p16.jpg) | 5:35 | 8,539 | 25.4 | 17.4 | 3 | `D379` |
| [P17](figures/p17.jpg) | 6:56 | 11,180 | 26.8 | 17.1 | 1 | `6D03` |
| [P18](figures/p18.jpg) | 10:28 | 17,727 | 28.2 | 17.4 | 3 | `29C1` |
| [P19](figures/p19.jpg) | 8:29 | 14,105 | 27.7 | 17.4 | 1 | `B7A3` |
| [RC2](figures/rc2.jpg) | 5:49 | 9,290 | 26.5 | 17.2 | 0 | `2ED3` |

- Every row records a confirmed requested stop (`E5/E5`), zero dropped ticks, zero underruns and zero late pages. Every attempted restart in this selection was verified. After a restart the sum covers the new segment through the stop midpoint. The sum cannot establish what a listener heard at the interruption.
- **P09** recorded 529 belt frames. Two complete passages of 899 ticks each take about 36.6 seconds combined. P10 introduced a separate belt FPS measurement. The P09 estimate comes from `BASELINE_P09.txt`.
- **P14 and P15** were the builds Justin timed by hand. See the [checklist](figures/p14-setup.jpg), [progress bars](figures/p15-boot.jpg) and [three waits](HISTORY.md#p15--three-waits-and-a-handful-of-stars). The eclipse photographs show [points inside the shadow](figures/p14-eclipse.jpg) and [the result with the mask](figures/p15-eclipse.jpg). The photographs capture different phases.
- **P19** shows the engineering report. It cannot distinguish the two versions of the credit on the flight card. RC1 carried forward the corrected spelling, “Sigma Seven Systems Ltd.”
- **RC2** ended with the volume at 70%. The other reports show 80%. The RC2 count is 15,526 whole pages × 256 samples plus 128 at the midpoint, or 3,974,784. The eighth sky had yet to appear when Justin stopped. There is no separate RC1 hardware photograph in this table.

## Pictures from the program

The [P01 frame](figures/p01.png) is from about 4.1 seconds into `Odyssey_XL_P01_Preview.mp4`, returned from double size to 608 × 431. The [two views from P05](figures/p05.png) come from `Odyssey_XL_P05_Camera_Study.png`.

The remaining PNGs show 1.0 Final. Each represents a 608 × 431 monochrome display. They illustrate the later appearance of scenes whose origins are described in earlier chapters.

- [Flight Deck](figures/menu.png) · [flight](figures/flight.png) · [totality](figures/totality.png) · [flight card](figures/home1.png) · [report](figures/run1.png)
- [The Veil](figures/sky1.png) · [Diamond Dust](figures/sky4.png) · [Twin Dawn](figures/sky5.png) · [Far Harbor](figures/sky2.png) · [The Still Point](figures/sky7.png) · [The Iris](figures/sky3.png) · [Fault Line](figures/sky6.png) · [Lighthouse](figures/sky8.png)

These eight frames can be located by pilot tick in `frames1.raw` from the direct test. Each record has a four-byte little-endian tick followed by 32,756 bytes of packed pixels, 76 bytes per row.

| Tick | Frame | Tick | Frame |
| ---: | --- | ---: | --- |
| 2,900 | [Belt](figures/belt.png) | 4,370 | [Side pass](figures/side.png) |
| 3,975 | [Roll](figures/roll.png) | 4,471 | [Cruise](figures/cruise.png) |
| 4,100 | [Line abreast](figures/line.png) | 5,805 | [Jump](figures/jump.png) |
| 4,205 | [High three-quarter](figures/high.png) | 9,352 | [Duel](figures/duel.png) |

The background test in `evidence/checks/atlas.log` counts 4,659 lit pixels in line abreast, 96 in each of the two cutaways and 4,659 on return to cruise. It also checks that both suns are absent during the cuts and visible again when the camera looks forward.

## Build records and 1.0 Final

The history draws on Justin’s contemporary flight reports, the P01–P05 notes, the P05A and later source and validation packages, and the hardware records carried forward into subsequent builds. In particular, P06D31’s README and P06D34’s validation notes describe the graphics caches and the 21.3 fps D33 flight, the P07 series records the playback tests and the Final archive contains `BASELINE_P07Z.txt` through `BASELINE_RC2.txt`. The X/ProFile loader shares its origins with [Vortex XL](../vortex-xl/HISTORY.md).

The following runs come from the **software model**. Their speeds belong to the model. The hardware comparison above ends at RC2.

| Final test | Elapsed | Frames | Samples | Sum | Record in the source archive |
| --- | ---: | ---: | ---: | ---: | --- |
| Direct boot | 6:48 | 12,264 | 4,640,384 | `A1B5` | `evidence/reports/direct.txt` |
| Extended tour | 12:24 | 23,511 | 8,470,144 | `F8DF` | `evidence/reports/tour.txt` |

In `evidence/checks/parity.log`, the direct test and a separate formation test compare RC2 with Final under matching inputs. The latter covered 2,943 frames and 1,160,320 samples. In both tests the frame data, audio bytes, timing and flight cards matched. See also `VALIDATION.md`, `SHA256SUMS` and `evidence/images.sha256`. These checks cannot predict how often the physical card might stall.

The Final loader reads 2,034 program blocks. The hand timings for P15 describe that earlier build only. The distribution and source archives are kept separately. These SHA-256 values identify the copies used for this account.

| File | SHA-256 |
| --- | --- |
| `Odyssey_XL_1_0_Final_Direct_Boot.zip` | `04da91fa6501f334d3a7cc4c560d49091da48abb1c4be4520e6cff64fcbe3896` |
| `Odyssey_XL_1_0_Final_XPF.img` | `7ae5afb44e810e238e3c946e79507d5e59dcaeb439744bca5a20b7c99842d32e` |
| `Odyssey_XL_1_0_Final_Source_and_Validation.zip` | `d3456124830aef43e542f80bd7f9b51ecd8165a146629b7ccef7d44a1a595bdd` |

## Credits

Justin Ried conceived the project, directed the design and tested it on the Macintosh XL. ChatGPT by OpenAI helped with programming, original music and artwork, validation and documentation. James MacPhail of **Sigma Seven Systems Ltd.** created the XLerator. Thanks also to **LisaList2.com** and to Daris A. Nevil, designer of the original LisaDAC. See the [hardware credits](../ATTRIBUTION.md) and [LisaVox XL references](lisavox-xl/SOURCES.md).

The Final credits identify XProFile Utility Community P03F and James MacPhail’s ProFile converter 1.1 as the sources of the warning volume and paired headers. The validation environment uses Musashi by Karl Stenerud, SoftFloat by John R. Hauser and the chips Z80 core by Andre Weissflog. Their notices accompany the source package.

[Apple Lisa Projects](../README.md) · [Development history](HISTORY.md)

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../ATTRIBUTION.md)
