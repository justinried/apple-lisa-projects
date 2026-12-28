# X/ProFile Utility · macOS

[Development history](HISTORY.md) · [Illustrated history, 13 pages](XProFile_Utility_Development_History.pdf) · [LisaList2 R2 release record](RELEASE.md) · [Sources and tests](SOURCES.md)

![Community 1.0 running without a card. The sidebar keeps the image tools available while Manage Card offers setup or troubleshooting.](figures/community-1-0.png)

**X/ProFile Utility 1.0** backs up and restores CompactFlash cards for the Apple Lisa and Macintosh XL. You can build an image or compare two backups on an Intel or Apple silicon Mac running **macOS Ventura 13.0 or later**, even without a reader.

**[LisaList2 announcement and discussion](https://lisalist2.com/index.php?topic=934.0)** · [Install and verify R2](RELEASE.md) · [Getting Started (PDF)](XProFile_Getting_Started_1_0_LisaList2.pdf)

LisaList2 R2 fixes a Gatekeeper warning that could prevent the card helper from opening. The signed application still shows **Community 1.0** (build 1000). [Check the ZIP](RELEASE.md#check-the-files) to tell the packages apart.

## Two switches on one card

The X/ProFile calls each virtual disk a **STAR**. In Run mode, **MODE** selects the physical IDE device. The built-in CompactFlash socket uses MODE 1 for both disks. **TARGET** selects a STAR on the chosen device.

| Built-in socket | TARGET | STAR | Macintosh XL boot test |
| --- | --- | --- | --- |
| MODE 1 | 0 | Even | [Odyssey XL](../odyssey-xl/README.md) |
| MODE 1 | 1 | Odd | [Vortex XL](../vortex-xl/README.md) |

Justin booted these two programs from one card on an XLerator-equipped Macintosh XL. The LisaList2 package includes no disk images. You can use the utility with your own images without an XLerator.

Follow the target numbers in the original screenshots. The app and its embedded guide still use “Primary” and “Secondary” beside the STARs. Those terms describe physical IDE devices. The separate guide corrects that distinction.

**Back up the card before writing.** A full write replaces the layout and both virtual disks. For a test that uses only files, see [Compare a copy](RELEASE.md#compare-a-copy).

## Follow the builds

| Builds | What changed |
| --- | --- |
| [P01 and P02](HISTORY.md#the-first-restore) | A Terminal read and restore, then a Finder launcher with Mac dialogs |
| [P03A and P03A1](HISTORY.md#the-window-that-stopped-at-one-button) | The native dashboard, a stalled scan and a faulty AppKit button lookup |
| [P03B](HISTORY.md#two-boots-from-one-card) | Import a tagged disk and boot both targets on the XL |
| [P03C and P03C1](HISTORY.md#one-error-for-two-files) | Expand a compact BLU image and diagnose a failed save |
| [P03D and P03E](HISTORY.md#put-it-back-exactly) | Export, swap, clear, refill and undo |
| [P03F, F1 and F2](HISTORY.md#what-will-this-button-change) | Separate the draft on the Mac from the card in the reader |
| [P03G and P03G1](HISTORY.md#the-card-with-the-wrong-name) | Set up an empty card, then verify a full backup and restore |
| [P03H and P03H1](HISTORY.md#three-answers-for-two-files) | One checksum per disk, a direct comparison and a swapped pair |
| [P03I RC1, P03I1 and P03I2 RC2](HISTORY.md#two-source-disks-both-numbered-zero) | Trace disks across slots and test the final XL pair |
| [Community 1.0](HISTORY.md#the-copy-that-people-would-open) | Universal build, Developer ID signature, notarization and launch |
| [LisaList2 R2](HISTORY.md#gatekeeper-blocked-the-card-helper) | Repackaged 1.0 and verified card access, backup, write, read-back and ejection on Golden Gate |

The [inventory](builds.csv) lists 19 development archives and three packages of the same 1.0 build. This repository preserves the illustrated record, [checksums](SHA256SUMS.txt) and guides. The software is distributed separately. No disk images or personal backups are stored here.

## Community support

X/ProFile Utility is an independent project offered free of charge to the Apple Lisa community. It is not a product of Sigma Seven Systems Ltd. Please don’t contact them for support with this utility. For help, ask fellow Lisa users at [LisaList2.com](https://lisalist2.com/).

[Credits and reuse](../ATTRIBUTION.md) · [All Apple Lisa projects](../README.md)
