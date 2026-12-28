# X/ProFile Utility 1.0 · LisaList2 R2

**Community Edition · Build 1000 · December 27, 2026**

[Getting Started (PDF)](XProFile_Getting_Started_1_0_LisaList2.pdf) · [Checksums](SHA256SUMS.txt) · [Gatekeeper investigation](HISTORY.md#gatekeeper-blocked-the-card-helper) · [Test results](SOURCES.md#gatekeeper-and-the-card-helper)

Get the ZIP from [Justin’s release announcement on LisaList2](https://lisalist2.com/index.php?topic=934.0). If you can’t see the attachment, sign in to the forum. Look for **`XProFile_Utility_1_0_LisaList2_R2.zip`** (7,855,411 bytes). R2 fixes the packaging problem that blocked Terminal from opening `Card Session.command`. The app still displays **Community 1.0**. Its version number alone cannot identify the package.

This repository documents the release. The separate LisaList2 ZIP contains the notarized app ZIP, a four-page guide, the optional source ZIP, instructions, credits, release notes and checksums. Bring your own card or disk image. The Mac utility requires no XLerator.

## Install on a Mac

| Requirement | Community 1.0 |
| --- | --- |
| Operating system | macOS Ventura 13.0 or later |
| Processor | Intel (`x86_64`) or Apple silicon (`arm64`) |
| Card access | A CompactFlash reader for physical operations |
| Signing | Developer ID Application signature by Justin Ried, Apple notarization and a stapled ticket |

1. [Check the download](#check-the-files) and expand `XProFile_Utility_1_0_LisaList2_R2.zip`. Open `Start Here.txt`.
2. Quit any older copy after card operations finish. Expand **`XProFile_Utility_1_0-notarized-R2.zip`** inside the new folder. Move **XProFile Utility.app** to Applications and launch it from there.
3. Read the [LisaList2 guide](XProFile_Getting_Started_1_0_LisaList2.pdf) supplied alongside the app. For the built-in CompactFlash socket, use MODE 1 in Run mode. TARGET 0 selects the Even STAR and TARGET 1 the Odd STAR. Some 1.0 screens and the built-in guide label the STARs “Primary” and “Secondary.” Those terms refer to the physical IDE devices. Follow the target numbers.

Justin tested R2 on Golden Gate (macOS 27.3.1). The minimum OS comes from both slices of the executable. Mojave 10.14.6 is too old. Testing on a second compatible Mac remains unconfirmed.

## If macOS blocks the card helper

The earlier package could open normally and still show [“Card Session.command” Not Opened](figures/gatekeeper-card-session.png) when the app first needed Terminal. The read-only layout check and the write operation both use this helper.

Choose **Done** and stop the operation. Check the ZIP name and digest before installing R2. With R2 installed, try **Manage Card → Check Card Layout** on a backed-up card first. If the warning returns, leave macOS security settings in place, avoid writing and [report the warning](#help-and-credits).

## Compare a copy

To try the file tools without a reader, start with a full X/ProFile image on your Mac.

1. Choose **Inspect a Card Image** and open your `.img` file. Check which targets contain disks.
2. Duplicate the file in Finder. Choose **Compare Card Images…** (⌘K) and select the original and the duplicate. Expect **Card images are identical**.
3. If the image holds two different disks, open it in **Build a Card Image**, choose **Swap Disks** and use **Review & Save…** to create a new file. Compare it with the original. Each disk checksum should follow its disk to the opposite target.

If two backups have matching STARs and different file checksums, the differences lie outside the disks’ data and stored tags. Headers, padding and the Mac volume can differ. If a target changes unexpectedly, keep both copies and investigate before writing. The layout check samples boot records. Only a full read checks every block, and booting the disk requires a separate test.

## Before writing a card

**A full write replaces the layout and both disks.**

- **Existing card.** Choose **Manage Card → Check Card Layout** for a read-only check. Even an unidentified disk may contain data. **Back Up Card…** verifies the saved image against a second read. Preserve that backup. It covers the X/ProFile extent, which can be smaller than the card.
- **New, empty card.** **Set Up a New Card…** helps check and rename the volume to `XPROFILE`. A write requires a separate decision. Decline prompts to initialize, format or repair a prepared card.
- **Write and verify.** Choose **Write Image to Card…**, check the file, both targets, the destination device and its capacity. Cancel if uncertain. Keep Terminal open and the reader connected. Enter a Mac password only at Terminal’s normal prompt if required. Wait for both a verified read-back and **Card ejected. Safe to remove.** If ejection is unclear, see page 4 of the guide.

## Check the files

From the folder containing the download, run

```sh
shasum -a 256 XProFile_Utility_1_0_LisaList2_R2.zip
```

The expected SHA-256 of the **outer ZIP** is

```text
813fa8dc3c9cf6bddfcece030382a8ed30d38a2483d1540c1c1631fd3668c631
```

Inside the extracted R2 folder, check the six files listed in its own manifest before expanding the app or source ZIP.

```sh
shasum -a 256 -c SHA256SUMS.txt
```

The [repository manifest](SHA256SUMS.txt) identifies the outer ZIP and all seven files in the extracted folder, including its manifest. The [source notes](SOURCES.md#the-corrected-guide) distinguish the guides preserved here. Use the [historical checksums](SHA256SUMS-historical.txt) only to identify earlier packages.

## Help and credits

X/ProFile Utility is an independent project offered free of charge to the Apple Lisa community. It is not a product of Sigma Seven Systems Ltd. Please don’t contact them for support with this utility. For help, suggestions or bug reports, reply in the [LisaList2 release thread](https://lisalist2.com/index.php?topic=934.0).

**Help → Copy Support Information** prepares a local summary. Review it before posting. **Copy Details** can include personal file paths.

[Project index](README.md) · [Credits and reuse](../ATTRIBUTION.md)
