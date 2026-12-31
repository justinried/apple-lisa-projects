# How LisaMusic keeps playing

[LisaMusic Beta 2](README.md) · [Getting Started (PDF)](LisaMusic_Getting_Started_P06A2.pdf) · [Apple Lisa Projects](../README.md)

The useful question on a 5 MHz Lisa was whether the music would keep playing once LisaWrite had the keyboard. The answer depended on where the music came from.

## One player, two ways to make sound

**Included Songs.** The LisaDAC synthesizes the music. The Lisa loads a short program and song data for the chosen volume, then the card can carry on without regular audio refills from the Lisa. The song bank contains 30 records of 2,304 bytes each. There are five levels for each of the six selections.

**My Library.** An imported recording needs a steady supply of samples. LisaMusic loads and verifies the selected track, locks its data segment in memory and primes two 256-sample pages on the card. While the card plays one page, the driver can prepare the other. At 7,580 samples per second, one page lasts about **33.8 milliseconds**.

The new **Lisa Office System configurable driver** requests an alarm for the next 20 ms clock tick. Its callback can decode and publish a page from the locked data without reading a file or waiting for LisaMusic’s next window update. The driver checks the transfer and releases the memory lock on final publication or a handled fault. The player then checks the end state. That separation is what lets LisaWrite take the front window.

A long track can spend noticeable time loading and checking before the first sound. An already loaded track may start sooner on replay. Opening LisaWrite first helps on the 2 MB test system. The tests below do not isolate how much of a launch delay comes from memory pressure, disk traffic or OS scheduling.

## What happened on the Lisa

Justin Ried tested a Lisa 2/5 with a stock 5 MHz 68000, 2 MB RAM, Lisa Office System 3, X/ProFile, Floppy Emu and the [slot layout in the guide](README.md#check-your-lisa-before-installing). These results span several builds.

| Build and test | Observation |
| --- | --- |
| Unified player, P05I r2 · LisaWrite already open | Justin edited a document during a 1:40 imported recording. All 2,968 pages played. The final display read `224/256` and `BG 85`. |
| P05I r2 · LisaWrite launched during the large recording | The music continued. LisaWrite showed “Just a moment…” and finished opening after the track ended. |
| P05I r2 · LisaWrite launched during Auld Lang Syne | Justin opened an existing document and began typing before the 39-second song ended. The player reported a clean finish. |
| P06A · cold boot | The installed driver passed the next startup check. The player skipped Install and played the previously imported recording. |
| P06A2 · same installation | The player reused the driver, the two disk icons fit on one row, and both collection boxes dimmed during playback. |

**Next test.** We’re looking for a second matching Lisa to try P06A2 without a prior driver, then cold boot, import a track and play it back.

## What gets installed

The desktop disk label is **LisaMusic Beta**. The tool is **LisaMusic Beta 2** (ID 571), with **P06A2** in the footer. Its five resources are the executable (50,176 bytes), phrase file (4,695), icon (814), songs (69,120) and driver (21,504). The executable uses three segments so each stays within the Workshop linker’s 32 KiB limit.

On the startup disk, setup checks the five resources. **Install** verifies the bundled driver, writes a new `{T571}STAGE`, reads it back and checks for a name conflict before renaming it to `SYSTEM.CD_LMUS6A`. It verifies the installed file again. An existing valid driver needs no new write. A failed setup can leave a stage file behind.

**Play** first checks the driver. For a new registration it checks boot device `#11`, confirms that the target is free and requires slot IDs `[128, 2, 0]`. It calls `CDMAKE` with `cd_perm = FALSE` and uses `DEVICE_CONTROL` on `-#1`. The driver ID is `$4C4D0509`. The file persists across boots. The registration is temporary and can last until shutdown. LisaMusic leaves Preferences and `SYSTEM.CDD` unchanged. Keep Preferences closed because its hardware check can reset the card.

P06A and P06A2 share the installed driver and the personal library, `LMG01.LMT` through `LMG12.LMT`. Run one version per cold boot. Discarding the tool icon leaves the driver and library behind. To roll back fully, wait for verified release, put the player away, shut down normally and return to your untouched volume. Avoid deleting system files by hand.

## Recording limits

Disk Maker runs locally in a browser. It converts a recording to 7,580 Hz unsigned 8-bit mono, packages it as a LisaMusic track and writes one or two tagged Lisa disks. The short `.IMG` suffix works on the tested Floppy Emu. All three filename options contain Disk Copy 4.2 data and tags.

| Limit | P06A2 |
| --- | --- |
| Library | 12 tracks in two groups of six |
| One 400K disk | 419,284 bytes including the header and 800 sector tags |
| One track alone on one disk | Up to 372,736 bytes |
| Larger track | Two matching `.LMP` parts, reassembled into one `.LMT` on import |
| One track in the library | 4,095 pages, 524,288 packed refill bytes, 533,054 total bytes maximum |

All three track limits apply. The page count gives a theoretical ceiling of about 138 seconds. Some recordings reach the byte limits sooner. Keep your original recording. Disk Maker can read a complete exported set back for checking before you transfer it.

## When something goes wrong

| What you see | What to do |
| --- | --- |
| **Unverified** | Leave the machine powered on and the window open. Do not retry, reset or change the hardware. Photograph the complete screen, including Step and OS numbers. Report whether the pointer moves and the speaker is silent. |
| Unexpected Install, driver conflict or setup failure | Stop and keep the files in place. Record the first message. Steps 80–83 check the startup volume, tool files and existing names. Steps 84–87 concern the driver copy. Step 11 checks the installed driver. |
| Start refused | Record both codes even if OS is zero. Step 13 includes the slot ID check. Verify the hardware description before planning another trial. |
| Card reset | Wait for an explicit **Restored and released**. Close Preferences before trying Play again. An unverified state takes priority over all other instructions. |
| Late refill | Stop testing and record the page and final status. A reading of `224/256` means the slowest observed refill was ready at sample 224, about 4.2 ms before the end of a page. `BG` counts updates to an inactive view. |
| File not contiguous | This refers to the Floppy Emu card layout. After safe ejection and power-off, make a fresh copy of the image onto a card with sufficient contiguous space. Cancel any request to repair, initialize or erase a disk. |

## Package checks

Compare the forum attachment with these SHA-256 values before mounting a working copy. On macOS, run `shasum -a 256 LisaMusic_P06A2.zip` in the download folder. In the extracted folder, `shasum -a 256 -c SHA256SUMS.txt` checks the contents. LOS may update a mounted disk.

```text
02a627c8f58dd802466587ef24515e8b1045a8302e080e8504561e46f5e46420  LisaMusic_P06A2.zip
cff8af499b757a2f90da697cd322de5a8e44059a3b60c7aac0d3adbf9cfc46b2  LM06A2.IMG
2172bb9f1f0ba61dabfacfb7e254af78b3be819e96433d798faba1119b82fd84  Disk_Maker.html
```

Host checks covered both DC42 checksums, the desktop catalog and the five extracted tool resources. The P06A2 icon, songs and driver matched P06A byte for byte. Host tests exercised setup with simulated OS calls and checked the collection controls across 2,112 draws. An offline Chromium test exported and reimported one- and two-disk WAV examples and rejected an over-limit recording. Physical Lisa results are listed separately above.

## Credits and sources

- **Justin Ried** directed the project and ran the hardware tests. **OpenAI’s ChatGPT** helped develop and debug the code, design tests, and prepare the documentation. The player illustrations are host renders of the P06A2 drawing routines with Lisa font metrics.
- **Daris A. Nevil** designed the original LisaDAC. See [warmech’s LisaDAC archive](https://github.com/warmech/lisa-lisadac). Thanks to **Tom Stepleton** for [Workshop library notes](https://lisalist2.com/lisalist1/2317.html) and to the LisaList2 community.
- **James MacPhail** of Sigma Seven Systems Ltd. created the [X/ProFile](http://sigmasevensystems.com/xprofile.html). The Floppy Emu LOS 3.1 blank provided the disk layout. The beta is an independent community project.
- The player uses Apple’s Lisa ToolKit. Host builds used [TorZidan’s LisaPascalCrossCompiler](https://github.com/TorZidan/LisaPascalCrossCompiler). The implementation notes above follow the player’s `ULMSND`, `UMUSIC` and `LMFILES` units and the 68000 driver alarm and stream routines.
- The first five songs were made for LisaMusic. **Auld Lang Syne** uses the traditional melody in [Jean Elouis’s 1806 score, printed page 3](https://archive.org/details/AuldLangSyne29577), with a new accompaniment. The arrangement plays on the card. Personal test recordings are excluded.
- Original documentation © 2026 Justin Ried, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent of his rights. See the [project license guide](../LICENSE) for exceptions. Third-party components, marks and artwork retain their own terms.
