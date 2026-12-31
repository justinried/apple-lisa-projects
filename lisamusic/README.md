# LisaMusic for the Apple Lisa

**Public beta · LisaMusic Beta 2 · P06A2** &nbsp; / &nbsp; [Getting Started (PDF)](LisaMusic_Getting_Started_P06A2.pdf) · [Driver, test results and checksums](SOURCES.md)

**Developer Source Release** · [Write a native configurable driver](developer/DRIVER.md) · [Printable guide (PDF)](developer/LisaMusic_Driver_Guide.pdf) · [Source and lab](developer/README.md)

Try the driver lab without a Lisa. [Download the offline walkthrough](developer/lab/registration.html?raw=1) and open it in your browser, or [download the developer source ZIP](downloads/LisaMusic-Developer-P06A2.zip?raw=1) to run the Pascal exercises. [Checksums and Git patch](downloads/)

On a 5 MHz Lisa 2/5, Justin Ried started a song, switched to LisaWrite and kept typing. The music played all the way through. LisaMusic is a native Lisa Office System 3 tool with a new configurable driver for the **LisaDAC** sound card.

![LisaMusic playing Night Flight. The source and volume boxes are dimmed, and Stop and Compact are available.](images/player.png)

*Full player, three seconds into Night Flight. Both illustrations on this page come from the P06A2 drawing code rendered on a modern computer.*

## Check your Lisa before installing

**This first beta targets one hardware layout.** When first registering the driver, the player checks the startup device and all three slot IDs. A LisaDAC alone is insufficient. Even if setup opens, playback can still refuse a different configuration.

| Component | Tested configuration |
| --- | --- |
| Computer | Lisa 2/5, stock 5 MHz 68000, 2 MB RAM, Lisa Office System 3 |
| Startup volume | X/ProFile on the built-in parallel port (`#11`). Use a backed-up test copy. |
| Slot 1 | Idle LisaDAC, ID 128. All 2 KiB of its SRAM must be expendable. |
| Slot 2 | Sapient parallel adapter, ID 2 |
| Slot 3 | Empty, ID 0 |
| Disk transfer | Floppy Emu in Lisa mode with a FAT32 card |

If your layout differs, please share it on [LisaList2](https://lisalist2.com/) before trying this build. Keep Preferences closed during use. Opening it can reset the card. Use one LisaMusic version per cold boot.

## Get the beta from LisaList2

Look for **LisaMusic_P06A2.zip** in the LisaMusic announcement on [LisaList2](https://lisalist2.com/). This directory contains the guide, technical notes and developer source. The forum package contains the installer disk, offline Disk Maker, printable guide and checksums. No Workshop build is required.

1. On a modern computer, extract the ZIP. Keep an untouched copy. With the Floppy Emu powered off, put a writable copy of **LM06A2.IMG** on its card. Keep the short filename and the Disk Copy 4.2 tags.
2. Boot the Lisa from your test hard disk and mount the image. Open **LisaMusic Beta**, select **LisaMusic Beta 2** and choose **File/Print → Duplicate**. Place the blinking copy on the startup disk. Cancel any overwrite, repair or initialization prompt.
3. Eject the diskette through LOS after copying. Open the hard-disk copy. On a clean volume, choose **Install** once to copy the driver. A verified P06A driver skips this prompt. Leave Preferences closed.
4. Look for **P06A2** at lower right. Start **Night Flight** at volume 3. After 24 seconds, look for **Restored and released**. Use **File/Print → Save & Put Away**, shut down normally, then boot without the diskette. The player should open without requesting another installation.

> **If you see “Unverified,” leave the Lisa powered on and the player open.** Do not retry or reset. Photograph the screen, including the Step and OS numbers, and ask for help on LisaList2. See the [troubleshooting notes](SOURCES.md#when-something-goes-wrong) for other messages.

## Play while you write

Open a scratch document in **LisaWrite** first. Bring LisaMusic forward, choose a volume and press **Play**. When you hear the music, click **Compact** and switch back to the document. Click the player again to **Stop** or **Expand**.

<img src="images/compact.png" width="336" alt="Compact player showing Auld Lang Syne with a progress bar, Stop and Expand">

A long recording can take a while to load and verify. Click Play once and leave the player in front while it checks the track. Starting LisaWrite for the first time while a long imported track plays can delay the document until the music ends. Menus may delay visual updates while audio continues.

| In the active player | Keys |
| --- | --- |
| Included Songs / My Library | **E** / **L** |
| Select a visible row / More or Back | **1–6** / **M** |
| Softer / louder / silent before playback | Main keyboard **−** / **=** / **0** |
| Play / Play All / Stop | **P** / **A** / **S** |
| Compact / Expand | **C** |
| Import / rescan disk | **I** / **D** |

**Play All** starts at the selection, wraps once within the collection and skips empty slots. It needs at least two songs. **Silent** disables playback. Use the main keyboard’s equals key for louder. The keypad plus key can bring up a desktop alert.

## Bring your own recording

1. Open **Disk_Maker.html** locally on a modern computer. Its **Beta 1** label is correct. Start with 15–30 seconds of your own 44.1 kHz, 16-bit PCM WAV. Listen to the mono preview and check the title. Disk Maker also accepts compatible FLAC and `.lmt` files.
2. Save the short **MUSIC01.IMG** names. Copy images individually to the card with the Emu off. For a split song, keep the matching pair together.
3. Mount the first music disk, choose **Import…** in the full player, select the title and click **Import**. Click **Disk** if the list needs refreshing.
4. For a two-disk track, wait for **Part 1 verified**. Eject through LOS, mount the matching second disk and choose **Part 2**. Wait for **Verified in My Library** before ejecting the final disk. Select the saved track and click **Play**.

Allow about 1 MB of free disk space for an import. **My Library** holds up to 12 tracks. [Recording limits and disk formats](SOURCES.md#recording-limits) explain what fits on one or two disks.

## What to report

The most useful next test is a **fresh installation on another matching Lisa**. Please reply in the LisaList2 thread with your hardware layout, LOS version, whether you saw Install once, and what happened after a cold boot. For playback problems include the track length, wait until first sound, and a photo of the final status.

[Apple Lisa Projects](../README.md) · [Credits and sources](SOURCES.md#credits-and-sources) · [License guide](../LICENSE)
