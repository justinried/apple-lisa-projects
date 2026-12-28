# X/ProFile Utility 1.0 · Community Edition

**December 27, 2026 · Build 1000**  
[Getting Started, corrected edition](XProFile_Getting_Started_1_0_Corrected.pdf) · [History](HISTORY.md) · [Evidence](SOURCES.md) · [SHA-256 manifest](SHA256SUMS.txt)

X/ProFile Utility backs up a CompactFlash card, builds a new image from individual disks, compares backups and restores an image to a card. The image tools work without a card reader. This page records the finished release. The software and disk images are distributed separately from these histories.

## Install on a Mac

| Requirement | Community 1.0 |
| --- | --- |
| Operating system | macOS Ventura 13.0 or later |
| Processor | Intel (`x86_64`) or Apple silicon (`arm64`) |
| Card access | A CompactFlash reader for physical operations |
| Distribution | Developer ID Application signature by Justin Ried, Apple notarization and a stapled ticket |

Expand `XProFile_Utility_1_0_Distribution.zip`, then open `XProFile_Utility_1_0-notarized.zip` inside it. Move **XProFile Utility.app** to Applications and launch it. Look for **Community 1.0** below the Lisa illustration. The [four-page guide](XProFile_Getting_Started_1_0_Corrected.pdf) covers setup, backups, writing and comparisons.

Justin confirmed this installation on Golden Gate 27.3.1. Mojave 10.14.6 is below the deployment target. The two architectures and their minimum OS versions were checked in the executable. Launch testing on a second compatible Mac remains unconfirmed. A first-open prompt or a separate request for card access may still appear.

## Compare a copy

This check uses files on the Mac. Leave the reader disconnected.

1. Expand `XProFile_Odyssey_Vortex_XL_1_0_Example.zip`. Keep the example’s `Read Me First.txt` and `Checksums.txt` handy.
2. Choose **Inspect a Card Image** and open `Odyssey_and_Vortex_XL.img`. Check the target assignments and the three SHA-256 values below.
3. Duplicate the image in Finder. Choose **Compare Card Images…** (⌘K), then select the original and the duplicate. Expect **Card images are identical**.
4. For a second test, open the original in **Build a Card Image**, choose **Swap Disks** and use **Review & Save…** to create a differently named file. Compare that file with the original. Both disk checksums should follow their disks to the opposite targets.

**The paired image has 20,022,272 bytes.** Each 5 MB Type 6 STAR contains 9,728 blocks. The two STAR digests also match the tagged ProFile exports of the standalone releases.

```text
Complete image
32e95cc479ceed19cf1eacbb7ca676c3a44708088a2785d5b246939fbf8a9c78

Target 0 · Even STAR · Odyssey XL 1.0
90726d6f4922dbedb8822230da81d19f23742df2afef267557f9b12485ce7cea

Target 1 · Odd STAR · Vortex XL 1.0
690c7c43843634ead051e75a31aab9540b67c49c8d7143a240130972ab3b8292
```

If two backups have matching STARs and different file checksums, the differences lie outside the disks’ data and stored tags. Headers, padding and the Mac volume can differ. If a target changes unexpectedly, keep both copies and investigate before writing. A boot record identifies a sample. It cannot verify every block or establish that a program will boot.

## Before writing a card

**A full write replaces the layout and both disks.** Use a spare card for the example.

- **Existing card.** Choose **Manage Card → Check Card Layout** for a read-only check. Even an unidentified disk may contain data. **Back Up Card…** verifies the saved image against a second read. Preserve that backup. It covers the X/ProFile extent, which can be smaller than the card.
- **New, empty card.** **Set Up a New Card…** helps check and rename the volume to `XPROFILE`. A write requires a separate decision. Decline prompts to initialize, format or repair a prepared card.
- **Write and verify.** Choose **Write Image to Card…**, check the file, both targets, the destination device and its capacity. Cancel if uncertain. Keep Terminal open and the reader connected. Enter a Mac password only at Terminal’s normal prompt if required. Wait for both a verified read-back and **Card ejected. Safe to remove.** If ejection is unclear, see page 4 of the guide.

## Boot the paired example

These requirements apply to the two example programs. Owners of other Lisa configurations can still use the Mac utility with their own compatible disks.

Both require a Macintosh XL with a 608 × 431 square-pixel display, 2 MB of Lisa RAM, a 16 MHz XLerator with at least 4 MB of fast RAM and the built-in speaker. Odyssey XL also requires a 68882 and LisaDAC 1.1 in slot 3. Vortex XL can run without those two additions.

**Cold boot only.** Both programs use XLerator RAM and can overwrite prior contents even if startup fails. Install the card with power off. For the internal X/ProFile with its built-in CompactFlash socket, leave **MODE at 1**. Set TARGET, power up and press Apple-1 for the internal parallel drive. Shut down fully before changing targets.

| TARGET | Program | Start and finish |
| --- | --- | --- |
| 0 · Even | [Odyssey XL 1.0](../odyssey-xl/README.md) | Check the Flight Deck for the FPU and LisaDAC. Press P to fly, then Q to finish. Wait for the switch prompt. |
| 1 · Odd | [Vortex XL 1.0](../vortex-xl/README.md) | Select 1, 2 or 3. To end a run, pause with P and tap Q. Press Q at the menu or end screen. At the farewell, press and release the front switch once and wait for power-off. |

The standalone downloads each place their program on Target 0. The paired image uses the order above. In Run mode, MODE selects the physical IDE device and TARGET selects a virtual disk on it. The original 1.0 app and embedded guide use “Primary” and “Secondary” for STARs in places. Follow the numbers and the [corrected guide](XProFile_Getting_Started_1_0_Corrected.pdf). The correction leaves the signed app and disk data intact.

## Check the files

The [manifest](SHA256SUMS.txt) uses paths to distinguish the repository guide from the files in the distribution. Its first entry identifies the exact corrected guide preserved from [pull request #9](https://github.com/justinried/apple-lisa-projects/pull/9). The other entries identify the distribution ZIP and selected files after extraction. A checkout alone contains only the guide from that list.

To check the repository guide, run this command from `xprofile-utility`.

```sh
shasum -a 256 XProFile_Getting_Started_1_0_Corrected.pdf
```

The result should be `fbb241b98ae416382a2a4f61af3f626aba78548a0ff9306756bda680bbe5708a`. The [source notes](SOURCES.md#the-corrected-guide) explain the two PDF hashes.

To check a downloaded distribution, run the following command **inside its extracted folder** using the manifest supplied there. The extracted example has its own manifest for checking its contents the same way.

```sh
shasum -a 256 -c SHA256SUMS.txt
```

The final app ZIP alone is 3,238,184 bytes. Its SHA-256 is `07e7f4f15c93e7e251a2575e20e4e6434ec4a82ee529c08bd73a6a937d11c609`. The ticket is attached to the application inside. The optional R2 source and validation ZIP includes the local build scripts and offline tests.

## Help and credits

X/ProFile Utility is an independent project offered free of charge to the Apple Lisa community. It is not a product of Sigma Seven Systems Ltd. Please don’t contact them for support with this utility. For help, ask fellow Lisa users at [LisaList2.com](https://lisalist2.com/).

**Help → Copy Support Information** prepares a local summary. Review it before posting. **Copy Details** can include personal file paths.

[Project index](README.md) · [Credits and reuse](../ATTRIBUTION.md)
