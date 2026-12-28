# Sources and tests · X/ProFile Utility

[History](HISTORY.md) · [Release record](RELEASE.md) · [Project index](README.md)

The account combines the development packages, Justin Ried’s reports and screenshots from Golden Gate, and comparisons of saved images. Hardware results below come from Justin. Tests using ordinary files, simulated devices or compiled controllers with simulated AppKit responses address narrower questions.

## The five sectors

For P03H the team reproduced `BLU_and_Vortex_P03C1.img` from the original compact BLU 0.9 distribution and Vortex XL P08. The result matched the full digest Justin recorded when he saved the image. Comparing this reconstruction with `XPROFILE-2026-12-27-114948.img` gave the following counts. The same comparison was repeated for this history. Each file had 39,106 sectors of 512 bytes.

| Sector, starting at 0 | First byte offset | Different bytes |
| ---: | ---: | ---: |
| 5 | 2,560 | 45 |
| 26 | 13,312 | 243 |
| 27 | 13,824 | 36 |
| 28 | 14,336 | 33 |
| 29 | 14,848 | 58 |
| **Five sectors** | | **415** |

Every changed byte fell in the Mac-visible volume. From byte 97,280 (sector 190) through the end of the files, the comparison found no differences. That includes both STAR headers, all stored records and the trailing sectors. This locates the changes. The comparison cannot identify which process made them.

```text
SHA-256 · P03C1 reconstruction
0157b7012924ebff599ff1f57013f3863fa9e0c7dd9a2add757df2239b5adeb0

SHA-256 · Golden Gate backup ending in 114948
b91fb5ff7e8422dd550f4d8333beec7e7f507d8e368e307704372ea89b3ee88c

Target 0 in both · BLU 0.9
568d36562eb4c906fb4b028b432297af2c2e43fa3bd2ed996ef04e72b0d99e37

Target 1 in both · Vortex XL P08
aeb29e5092696464ea05841de6bfaa50da5c8dbb006f2665982ffebc2c2f8d9e
```

The [H1 comparison](figures/h1-two-backups.png) used the 114948 and 122452 backups. The [RC1 comparison](figures/rc1-compare.png) used the Odyssey/Vortex image and a backup ending in 154628. Neither screenshot measures the 415 bytes. They demonstrate the same comparison outcome on different inputs.

## Reading a Type 6 disk independently

The following calculation describes these two 5 MB Type 6 STARs. Other disk types, sizes and missing targets need their own layout checks. The app checks the headers and geometry before it follows any mapping.

1. Choose side `s`, 0 for Even or 1 for Odd. Read the 512-byte header at sector `190 + s`. Its 16 bytes at offsets 448–463 give a permutation of 0 through 15.
2. For each logical block `b` from 0 through 9,727, read the lane from `map[b % 16]`. The tag sector is `192 + s + 64 × floor(b / 16) + 4 × lane`.
3. Take the first 20 bytes of the tag sector, then all 512 bytes of the sector two positions later. Append the two fields in that order. Repeat in ascending logical block order.
4. Compare the resulting stream directly with the exported ProFile disk and compute its SHA-256. Hash the original `.img` separately for the whole-file result.

For each disk, 9,728 × 532 gives **5,175,296 bytes**. The reconstruction and the 114948 backup produced identical streams on each side. Repeating the extraction on `Odyssey_and_Vortex_XL.img` yielded byte-for-byte matches with the separate `.image` files in the two final direct-boot archives. The [three release digests](RELEASE.md#compare-a-copy) agree with the example’s `Checksums.txt`.

The actual implementation in `Source/TargetDigest.h` collects groups of sectors and puts each record into bus order. `Star.h` handles layout checks and `Compare.h` interprets the results. A prepared blank disk has a digest. An absent disk has none. Type 8 stores data without tags. The checksum omits physical placement, so an exchange of two different disks reverses their digests.

## How the test results were assigned

The [build inventory](builds.csv) records the exact names, byte lengths, archive file counts and SHA-256 values of 19 retained development ZIPs. The counts exclude directory entries. Each ZIP passed a CRC read and the app versions come from the bundled `Info.plist` where present. P01 and P02 have no app bundle. The packages are kept outside this repository.

A build’s own validation report often predates the physical test. The next package usually preserves that outcome. For example, P03C documents the two successful **P03B** boots.

| Milestone | Evidence and scope |
| --- | --- |
| P01 → P02 | P01 `Validation.txt` describes simulated devices. P02 `Validation.txt` records the later Terminal backup, BLU restore, ejection and XL boot, and compares both imaging routines. |
| P03A → A1 | P03A1 `Validation.txt` traces the button lookup using compiled arm64 code with simulated controls. P03B records the A1 restore and real BLU boot. |
| P03B | P03C `Validation.txt` records read-back and the two XL boots. The full-size BLU base produced a complete image beginning `5ecbf4b0`. |
| P03C → C1 | Their validation notes document compact BLU geometry, the ambiguous error and file-change tests. P03D’s `P03C1-Baseline.txt` records the later Mac import, backup and restore. |
| P03D | `XProFile_P03D_Known_Good.txt` records four Mac file tests. Its 270 automated and simulated checks are a separate count. |
| P03E | P03F’s `P03E-Baseline.txt` records the four draft tests, including the two BLU sources, Undo and a byte-identical refill. |
| P03F → F2 | First Use walkthroughs, extracted BLU comparison and minimum-window checks. A walkthrough describes a planned check unless a result was also recorded. |
| P03G → G1 | P03H’s `P03G1-Baseline.txt` records setup, rename, first write, read-back, eject, a verified two-read backup and restore. |
| P03H → H1 | P03H `Validation.txt` documents the five sectors. P03I’s `P03H1-Baseline.txt` separates the P03H spare-card write from the later comparisons. |
| P03I RC1 | `Release Notes.txt` and the eight light/dark captures described in P03I2 document swap reporting, the paired draft, save, write and later backup. |
| P03I1 | Its validation report covers a private rehearsal with Odyssey P19 and Vortex P10. These were development disks tested offline. |
| P03I2 RC2 | The RC2 report checks the two final direct-boot archives. The 1.0 R2 `Validation.txt` adds Justin’s Golden Gate results and both Macintosh XL boots and shutdowns. |
| 1.0 | R2 validation, the signed app package, Terminal results for both copies and Justin’s launch from Applications on his MacBook. See [the release record](RELEASE.md). |

The final pair ran on Justin’s square-pixel Macintosh XL with 2 MB Lisa RAM, a 16 MHz XLerator with 16 MB of fast RAM, a 68882 and a LisaDAC 1.1 in slot 3. The [minimum requirements for the examples](RELEASE.md#boot-the-paired-example) differ from that machine’s installed memory.

## What the final package establishes

The distribution archive is 9,797,619 bytes. The app ZIP inside matched Justin’s original upload exactly. The R2 source package records the change from P03I2 (0.3.17, build 317) to 1.0 (1000). The displayed version, guide, metadata and packaging changed. The transfer engine, setup, disk formats, comparison, target digests and recognition code carried forward.

- The signed app’s `Info.plist` and the `LC_BUILD_VERSION` commands of its Intel and Apple silicon executables specify macOS 13.0. The Mac preflight confirmed both architectures. Nine compiler warnings appeared per architecture, including calls passing nil to nonnull resize handlers and a deprecated workspace call. The early stop came from the `lipo` invocation.
- On Golden Gate, the stapled app and a copy extracted from the completed ZIP both passed signature verification, ticket validation and Gatekeeper assessment. The reported source was `Notarized Developer ID`. Archive checks here verify file identity. The macOS assessments and actual launch were performed on Justin’s Mac.
- The R2 `Tests` folder includes `setup-fixtures.zsh`, `write-review.zsh`, `image-safety.zsh`, `compare-images.zsh` and `verify-example.zsh`. Simulated devices cannot establish physical write, ejection or boot behavior.
- The history retains application windows and checksum measurements. It excludes disk contents, personal backups, signing credentials, certificate screens, private paths and raw session logs.

## The corrected guide

[Getting Started](XProFile_Getting_Started_1_0_Corrected.pdf) is the exact file introduced in [#9](https://github.com/justinried/apple-lisa-projects/pull/9) at [77054e9](https://github.com/justinried/apple-lisa-projects/commit/77054e983689d14952b72e50877850addf172c78). It distinguishes MODE from TARGET. All guide links in this project use that copy.

The PDF inside the separate distribution has the same filename. The four pages matched in extracted text and rendered pixels at 72 dpi, with the same outline and link destinations. The bytes differ. The [checksum manifest](SHA256SUMS.txt) lists the repository guide at the top level and the packaged copy under its distribution folder.

## People and references

Justin Ried directed the project, tested the Mac workflow and physical hardware, supplied the screenshots and signed the release. OpenAI’s ChatGPT assisted with development, testing, packaging and documentation.

James MacPhail of Sigma Seven Systems Ltd. created the [X/ProFile](http://sigmasevensystems.com/xprofile.html). His public-domain CF Card Tool 1.4 and ProFile converter 1.1 informed this work. The X/ProFile manual’s Run mode description and switch tables on pages 16–17 explain the physical device and STAR selections. [Basic Lisa Utility](http://sigmasevensystems.com/blu) supplied the early boot reference. The other two disks have their own [Odyssey XL](../odyssey-xl/SOURCES.md) and [Vortex XL](../vortex-xl/SOURCES.md) records.

See [attribution](../ATTRIBUTION.md) and the [license guide](../LICENSE) for reuse. The original tools retain their terms. Questions about this independent utility belong at [LisaList2.com](https://lisalist2.com/).
