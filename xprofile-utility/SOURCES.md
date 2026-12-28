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

For each disk, 9,728 × 532 gives **5,175,296 bytes**. The reconstruction and the 114948 backup produced identical streams on each side. Repeating the extraction on `Odyssey_and_Vortex_XL.img` yielded byte-for-byte matches with the separate `.image` files in the two final direct-boot archives. The [three test image digests](#the-paired-test-card) agree with the original pair’s `Checksums.txt`.

The actual implementation in `Source/TargetDigest.h` collects groups of sectors and puts each record into bus order. `Star.h` handles layout checks and `Compare.h` interprets the results. A prepared blank disk has a digest. An absent disk has none. Type 8 stores data without tags. The checksum omits physical placement, so an exchange of two different disks reverses their digests.

## How the test results were assigned

The [build inventory](builds.csv) records the exact names, byte lengths, archive file counts and SHA-256 values of 19 development ZIPs, followed by three distributions of Community 1.0 (build 1000). File counts cover each outer archive, counting a nested ZIP once and excluding directories. Each ZIP passed a CRC read and the app versions come from the bundled `Info.plist` where present. P01 and P02 have no app bundle. The packages are kept outside this repository.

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
| P03I2 RC2 | The RC2 report checks the two final direct-boot archives. The original 1.0 source package’s `Validation.txt` adds Justin’s Golden Gate results and both Macintosh XL boots and shutdowns. |
| 1.0 | Justin verified the signature and ticket, checked Gatekeeper’s assessment on two copies and opened the app from Applications. |
| LisaList2 | The first utility-only package still contained the original app ZIP. Justin reported that Gatekeeper blocked the helper for both a write and a layout check. |
| LisaList2 R2 | Repackaged the same app. Justin confirmed that all [card tests](#gatekeeper-and-the-card-helper) passed on Golden Gate. |

## What the final package establishes

The [LisaList2 R2 release](RELEASE.md) uses the original signed 1.0 app. The [current manifest](SHA256SUMS.txt) records the final download and its contents. The [historical manifest](SHA256SUMS-historical.txt) identifies the original files and the first LisaList2 ZIP.

Justin’s [December 27 announcement on LisaList2](https://lisalist2.com/index.php?topic=934.0) describes the app, guide and source code. It identifies the release as 1.0. The filenames and [checksums](SHA256SUMS.txt) come from the preserved archives.

| Distribution | Bytes | Contents |
| --- | ---: | --- |
| `XProFile_Utility_1_0_Distribution.zip` | 9,797,619 | Original app ZIP, optional XL pair and local HTML page |
| `XProFile_Utility_1_0_LisaList2.zip` | 7,859,421 | Same app ZIP, standalone guide and source for LisaList2. No example disks or `index.html` |
| **`XProFile_Utility_1_0_LisaList2_R2.zip`** | **7,855,411** | Repackaged app ZIP, updated notes and manifests. Same standalone guide and exclusions |

The name `Source_and_Validation_R2` in the first distribution referred to an earlier **source** revision. **LisaList2 R2** identifies the final **distribution**. All three packages carry the same universal executable. The transfer engine, setup, disk formats, comparison, target digests and recognition code carried forward from P03I2.

The signed app’s `Info.plist` and both `LC_BUILD_VERSION` commands specify macOS 13.0. The Mac preflight confirmed both architectures. Nine compiler warnings appeared per architecture, including calls passing nil to nonnull resize handlers and a deprecated workspace call. The early stop came from the `lipo` invocation.

## Gatekeeper and the card helper

**Observed on Golden Gate 27.3.1.** The stapled app and the copy extracted from the original app ZIP passed signature verification, ticket validation and Gatekeeper assessment. Both reported `source=Notarized Developer ID`. The [warning on the write screen](figures/gatekeeper-card-session.png) named the helper. Justin reported the same failure with **Check Card Layout**.

In the R2 source ZIP, `Source/Dashboard.m` opens `Card Session.command` with Terminal when no session is running. Starting the dashboard alone skips that step. The installed-copy diagnostic found matching hashes for all 11 files, execute permission on the helper and a valid signature and ticket. It found `com.apple.quarantine` on the helper and no such attribute on the outer app bundle.

**Archive evidence.** Both earlier packages contained the same 3,238,184-byte app ZIP. Eight AppleDouble files under `__MACOSX/` carried the same Safari quarantine value for `Info.plist` and all seven resources, including the helper. These records had no resource fork data or other extended attributes. The 3,233,151-byte R2 app ZIP omits them. Comparing the two archives confirmed identical paths, permissions and timestamps for all five directories and 11 files, and identical bytes for every file.

```text
SHA-256 · Original app ZIP
07e7f4f15c93e7e251a2575e20e4e6434ec4a82ee529c08bd73a6a937d11c609

SHA-256 · LisaList2 R2 app ZIP
b2dc47e404e849d0da41e84c81f8801a8f2cabdfac2a9c7a6b7745496b1a7715

SHA-256 · Contents/Resources/Card Session.command in both
f52a2c26402182c8788091af29cf1098cbf8eaea84db3ffba7a2c6b5d99a5d72
```

The result points to inherited download metadata as the likely trigger. The test did not isolate every aspect of macOS policy. [Apple Developer Technical Support](https://developer.apple.com/forums/thread/772398) explains how quarantine metadata can travel with individual files. R2 preserved the signature and stapled ticket without rebuilding, re-signing or submitting the app for notarization again.

**Verification after repackaging**

| Check | Result | Evidence |
| --- | --- | --- |
| Package integrity | All 6 distribution entries, 39 source entries and 7 sealed resource hashes matched | Fresh extraction and manifest checks |
| Offline cases | 34 setup cases and 25 write-review cases passed | `Tests/setup-fixtures.zsh` and `Tests/write-review.zsh` from the LisaList2 R2 source ZIP |
| Check Card Layout | Passed with the installed R2 copy | Justin’s Golden Gate report |
| Back Up Card… | Backup verified against a second read | Justin’s Golden Gate report |
| Write Image to Card… | Spare-card write, read-back verification and automatic ejection passed | Justin’s Golden Gate report |

For future releases, check the exact download in Finder after a Safari download. Start with no card session running so the read-only layout check has to open Terminal. Verify a backup before testing a write on a spare card. Check read-back and ejection separately. The R2 source ZIP includes `Maintainer/Distribution.txt` and a read-only comparison tool alongside the two offline suites.

## The corrected guide

[Getting Started](XProFile_Getting_Started_1_0_Corrected.pdf) is the exact file introduced in [#9](https://github.com/justinried/apple-lisa-projects/pull/9) at [77054e9](https://github.com/justinried/apple-lisa-projects/commit/77054e983689d14952b72e50877850addf172c78). It distinguishes MODE from TARGET. The original distribution copy shares that filename and renders identically at 72 dpi, with the same text, outline and links. Its bytes differ. The [historical manifest](SHA256SUMS-historical.txt) distinguishes the two by path.

The [LisaList2 guide](XProFile_Getting_Started_1_0_LisaList2.pdf) retains those switch corrections and uses generic disks. The repository copy, the standalone R2 PDF and `Source/Resources/Getting Started.pdf` in the R2 source ZIP all have SHA-256 `78e3050919e2cf119fa5472551e79cc360ecc09da163040a7de54b10c0007219`. The signed app retains its original built-in guide.

## The paired test card

These two programs were used during development and are absent from the LisaList2 package. Justin tested the final pair with P03I2 on a square-pixel Macintosh XL with 2 MB of Lisa RAM, a 16 MHz XLerator with 16 MB of fast RAM, a 68882 and a LisaDAC 1.1 in slot 3.

**The paired image has 20,022,272 bytes.** Each 5 MB Type 6 STAR contains 9,728 blocks. The two STAR digests also match the tagged ProFile exports of the standalone releases.

```text
Complete image
32e95cc479ceed19cf1eacbb7ca676c3a44708088a2785d5b246939fbf8a9c78

Target 0 · Even STAR · Odyssey XL 1.0
90726d6f4922dbedb8822230da81d19f23742df2afef267557f9b12485ce7cea

Target 1 · Odd STAR · Vortex XL 1.0
690c7c43843634ead051e75a31aab9540b67c49c8d7143a240130972ab3b8292
```

Both programs require a Macintosh XL with a 608 × 431 square-pixel display, 2 MB of Lisa RAM, a 16 MHz XLerator with at least 4 MB of fast RAM and the built-in speaker. Odyssey XL also requires a 68882 and LisaDAC 1.1 in slot 3. Vortex XL can run without those two additions.

**Cold boot only.** Both programs use XLerator RAM and can overwrite prior contents even if startup fails. Install the card with power off. For the internal X/ProFile with its built-in CompactFlash socket, leave **MODE at 1**. Set TARGET, power up and press Apple-1 for the internal parallel drive. Shut down fully before changing targets.

| TARGET | Program | Start and finish |
| --- | --- | --- |
| 0 · Even | [Odyssey XL 1.0](../odyssey-xl/README.md) | Check the Flight Deck for the FPU and LisaDAC. Press P to fly, then Q to finish. Wait for the switch prompt. |
| 1 · Odd | [Vortex XL 1.0](../vortex-xl/README.md) | Select 1, 2 or 3. To end a run, pause with P and tap Q. Press Q at the menu or end screen. At the farewell, press and release the front switch once and wait for power-off. |

The standalone downloads each place their program on Target 0. The paired test image used the order above. The repository preserves measurements and application windows. It excludes disk contents, personal backups, signing credentials, certificate screens, private paths and raw session logs.

## People and references

Justin Ried directed the project, tested the Mac workflow and physical hardware, supplied the screenshots and signed the release. OpenAI’s ChatGPT assisted with development, testing, packaging and documentation.

James MacPhail of Sigma Seven Systems Ltd. created the [X/ProFile](http://sigmasevensystems.com/xprofile.html). His public-domain CF Card Tool 1.4 and ProFile converter 1.1 informed this work. The X/ProFile manual’s Run mode description and switch tables on pages 16–17 explain the physical device and STAR selections. [Basic Lisa Utility](http://sigmasevensystems.com/blu) supplied the early boot reference. The other two disks have their own [Odyssey XL](../odyssey-xl/SOURCES.md) and [Vortex XL](../vortex-xl/SOURCES.md) records.

See [attribution](../ATTRIBUTION.md) and the [license guide](../LICENSE) for reuse. The original tools retain their terms. Questions about this independent utility belong at [LisaList2.com](https://lisalist2.com/).
