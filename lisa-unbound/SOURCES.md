# Lisa Unbound · Sources and test records

[History](HISTORY.md) · [Scene guide](README.md) · [Illustrated PDF](Lisa_Unbound_Development_History.pdf)

This account uses Justin Ried’s project notes, the Test01–Test04AZ packages, the successive hardware reports, and the surviving photographs and recordings. Dates are Pacific time. The original archives remain outside this documentation directory. Names below identify the records used and where the next experiment picked up.

## How the record was read

The release README often says a machine run is pending. Check the **next** release for the previous result. For example, the 03M package defines the full memory test. The start of `README_Test03N.md` records the pass photographed in `IMG_8398.jpeg`. A software report preview can show different values from the physical run.

The surviving sequence has 81 numbered test stages, counting 01, 02, 03, 03A–03Z, 04A–04Z and 04AA–04AZ. The 04AF entry is a recovered binary with supporting records. Its missing source archive was never used to build 04AG. Checksums were checked against the preserved archives. We used the recorded validation results and did not run new hardware benchmarks.

## From BLU to four acts

| Evidence | Interpretation |
| --- | --- |
| `Lisa_Unbound_Project_Notes_and_Progress_Update.md` and `BLU_Checksum_Retest_Notes.md` | The December 13 checkpoint covers the original goals, hardware, old BLU provenance through 03D, the repeat crash of 03C on a good disk and the 03K pass. The physical result for 03L appears later. |
| `Vendor_Init_Trace.md`, `Mapping_Evidence.md`, 03K–03N READMEs | The vendor startup sequence and tagged windows are compared with CPU reads. The XLerator 16 manual and modification notes distinguish the software limit from the board tests. 03L sampled across banks. 03M checked all bytes one bank at a time. |
| 03O–03Q READMEs | The photographs identified as `IMG_8400.jpeg`, `IMG_8401.jpeg` and `IMG_8402.jpeg` support the response-register, arithmetic and fast-worker results respectively. |
| `Q.mov`, `IMG_8404.mov` and `S.mov` as analyzed in 03R, 03S and 03T | Dividing 256 frames by the observed animation intervals gives roughly 6, 11 and 19 fps. R was bracketed at 10.67–11.23 fps and S at 18.03–20.14. The videos do not time individual frames. Matching frame hashes are from software comparisons. |
| 03T–03W release notes and `Boot_and_LisaDAC_Plan.md` | The sequence evolved from Liquid Logic to Lisa by Design. The W hardware run and deferred Selector trial are distinct from the standalone disk image’s modeled checks. |

## LisaDAC evidence

The ROM prefix matched the 1.1 reference. That comparison does not identify every byte of the EPROM or a board revision. The original 03X–04F packages record the slot checks, SRAM tests, Z80 handshake, DAC write, interrupt edge, wake protocol and power service.

- [Streaming](HISTORY.md#04g04p--the-pop-the-checksum-missed) draws on the 04G–04S READMEs and individual hardware reports. The photograph [CRT_20261214_214427.jpeg](figures/04p.jpg) preserves the failing repeat of 04P. Its earlier clean result appears in the 04Q package.
- [Workload controls](HISTORY.md#04q04ac--the-sound-stopped-on-a-still-screen) use the 04T–04AA run reports and the 04AB and 04AC three-cold-boot reports. [CRT_20261215_093834.jpeg](figures/04w.jpg) shows the successful repeat of 04W. The first report had timed out after 16 blocks. Both observations count.
- [Autonomous playback](HISTORY.md#04ad04ai--what-fit-inside-two-kilobytes) uses the AD and AE cold-boot records, `Test04AF_Three_Run_Results_Report.md` and the AG, AH and AI hardware reports. The AF recovery report identifies the binary. The AG README records the restart from AE.
- [Full-screen test](HISTORY.md#04aj04al--the-970-frames-after-the-music) uses `Test04AJ_Hardware_Run_Report.md`. Of 78 photo rows, 72 matched the nominal model. Differences included initial SRAM contents, scheduling and progress counters. The physical split was 54 + 970 frames. The model split was 24 + 1,000. In both cases the finite cue completed.
- [Longer audio](HISTORY.md#04am04ar--what-a-silent-card-could-still-tell-us) uses the AK handoff and clock analyses, `04AL_Hardware_Incident.md` and the AM–AR hardware evidence packages. AQ’s matching diagnostic bytes are a reachable model state. One stack word differed. AR’s two stopped captures agreed, but neither supplied a live Z80 instruction trace. The reason for the premature silence remains unresolved.

## Visuals and the hidden game

The AS–AV release notes and hardware reviews distinguish the six-chapter experiments from the final five-scene version. The [cover](figures/04au-script.jpg) and [Chrome](figures/04au-chrome.jpg) are stills at 17 and 52 seconds of Justin’s `CRT_20261216_133109.mov`. AU’s two photographed reports recorded 64 script frames, 56,064 transformed vertices, ten Chrome views and 102,144 primary rays.

The Lisa script is Apple Computer’s wordmark. The project’s `Logo_Attribution.md` credits the [vector reference on Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Apple_Lisa_Logo.svg) and Rocky Bergen’s [Lisa 1 papercraft](https://rockybergen.com/whatsnew/2019/10/17/apple-lisa-1-papercraft-design). The demo extruded three contours into a shallow solid. These images document an independent project.

The 04AZ archive retains prior runs in `hardware04av` through `hardware04ay`. The AX hardware review describes three waves, the XL Core and victory. The AY photographs [before G](figures/04ay-Before1.jpg) and [after G](figures/04ay-After3.jpg) are page one of the two respective reports. The latch analysis cites Apple’s hardware manual §4.7.4, CPU drawing 050-4009-F and the ROM video-check sequence. The corrected model reproduces the timeout without forcing it.

04AZ’s release notes predate the physical result. Justin subsequently confirmed the Lisa Defender launch repair when supplying the demo for AetherWing XL P02. That project’s `Recovery_Handoff.md` and `docs/PROVENANCE.md` record the matching binary. The confirmation supplies no calibrated frame rate.

### Figure key

The concept sheet, 03U four-act preview and 04AT workstation comparison are original project studies or previews. The monochrome reports are the saved 03J case 1, 03M case 0, 03P case 0, 04A case 0 and 04AJ case 0 previews. First Light frames 48 and 160 come from 03Q. The small cube is 04L pose 64.

In 04AZ the first four scenes use frame 127 and the script uses frame 12. The two Lisa Defender frames come from the elapsed-time test case 11, including the live FPU boss view. These are software captures of the program drawing. The blue CRT images and the two 04AU video stills document physical hardware.

## Selected release identities

These hashes identify the original BLU payloads, which are excluded from the repository.

| Test | Bytes | SHA-256 |
| --- | ---: | --- |
| 03M | 37,248 | `1e792dfcda407976733e65e7370551e2e62c411cfbc7f726e449271f9679c896` |
| 03W | 58,112 | `8de3cf31d8b6b3ae73ed175cf91be5f9aacf0ff8dcbb3542ba0e0d22dc6c77aa` |
| 04AA | 55,424 | `7dda08162dfe78b8f5b3d9b1b95f79054686468b892dbde3d8ec00fefc3ba05f` |
| 04AF | 57,344 | `7e21966ccd49a285a5856e51052d1529ce9e803f72915fabc259f27a5af808c6` |
| 04AJ | 57,600 | `d975ba90313335a473a6b431eb125604fc12f2d0b1f3cfce81927aa67e8bbc7b` |
| 04AR | 64,768 | `347798c8ba1abb4ec43d6d3cc8b614a67a7244936e095e138400f511b395e295` |
| 04AU | 64,000 | `e82216553bb036b9e59ff556360d0b5cf2ce8f5b28e065a2d897e129eb13d77a` |
| 04AZ | 60,160 | `23bbcae3416af1b65ea2ec4d1b1d76e80be766af89316192e9f3851e43ae2c15` |

[Return to the final sequence](HISTORY.md#04az--five-scenes-and-one-more-surprise)
