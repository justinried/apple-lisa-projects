# From one request to background music

[Driver guide](DRIVER.md) · [Source index](README.md) · [Validation](TESTS.md)

When LisaWrite takes the keyboard, LisaMusic may have to wait to paint its timer. The audio path has a different deadline. At 7,580 samples per second one 256-sample page lasts about **33.8 ms**. The foreground window cannot be responsible for meeting that deadline.

## Read the program in this order

| File | Start with | Responsibility |
| --- | --- | --- |
| [MMUSIC](player/MMUSIC.TEXT) | `LMPump` | ToolKit process lifetime |
| [UMUSIC](player/UMUSIC.TEXT) | `TLMView` | Window, document and selection classes |
| [UMUSIC2](player/UMUSIC2.TEXT) | `Draw` and `ChoiceBox` | Monochrome art, controls, dimming and hit testing |
| [UMUSIC3](player/UMUSIC3.TEXT) | `Refresh` and `Perform` | Compact mode, selective redraws and input |
| [LMFILES](player/LMFILES.TEXT) | `LMP0` and `LMT0` file handling | Disk reading, import, verification and library |
| [LMCHECK](player/LMCHECK.TEXT) | `LMVALID` | 68000 validation of the track and cumulative sample checks |
| [ULMSND](player/ULMSND.TEXT) | `StartOne` and `FinishOne` | Installation, control messages and verified cleanup |

The three application segments measure 18,234, 10,476 and 18,552 bytes in this link. Keeping the ToolKit code in separate segments solved the earlier oversized single-segment link.

## One ordinary play operation

`SendPkt` places a 44-byte record between two 32-bit guard values. It checks the device on each send. The code is `$424B`, the protocol tag is `P05I`, the operation is in word 1 of the long-integer array and the last element is `END!`. P06A2 retains this earlier wire identity. HELLO uses an independent demonstration protocol.

| Step | Exchange | Check before proceeding |
| --- | --- | --- |
| 20–21 | `STAT`, and `OPEN` if phase 4 | Confirm phase 0. A released control block may need to be acquired again. |
| 22–23 | `SAVE`, then `STAT` | Two full reads of 2,048 card bytes agree. Keep the receipt. Confirm phase 2. |
| 24–25 | `TEST`, then two guarded `STAT` requests | Same saved checksum and verified original byte. Phase 8 is the pre-play gate. |
| 26 | `PLAY` with the start token and selection key | Verify the running reply, phase 9, before reporting playback. |
| 30–31 | `PLAY` with the join token, then `STAT` | Check both restoration receipts, phase 5, and the completion, stop, reset or short-play result. |
| 32–33 | `DROP`, then `STAT` | Require the release receipt and an independent phase 4 reply. |

For a successful transition within an Included Songs set, `FinishOne(TRUE)` can keep the verified owner for the next song. Dropping the control block, releasing a buffer lock and removing a device registration are distinct operations. An uncertain write is never a reason to repeat the start command.

## Included Songs

The six songs each have five volume records, in song-major order. Each record holds a 2,048-byte card program and data plus 256 bytes reserved for reference checks. `ReadSong` chooses one 2,304-byte record. At full scale the synthesizer runs on the card independently of recurring Lisa audio transfers.

[card.py](songs/card.py) reads five editable CSV scores and [timbres.py](songs/timbres.py) supplies the original tables. [player.py](songs/player.py) emits the Z80 synthesizer. [syne.py](songs/syne.py) adds the traditional sixth selection and guards a restart. [songs.py](songs/songs.py) generates the 30 records, verifies reference checks and emits the record CRCs used by the driver. An edit here changes the resource identities. Keep experiments separate from the exact release target.

## My Library

[Disk Maker](maker/Disk_Maker.template.html) converts local audio into unsigned mono samples. The storage budget depends on the recording. `LMT0` has a 64-byte header, two initial uncompressed pages, one big-endian 16-bit prefix check per page and a packed tail. For `n` pages and `r` packed bytes, the file occupies `576 + 2*n + r` bytes. The limits are 2 through 4,095 pages and 524,288 packed bytes. The packed limit may be reached well before the page limit.

For larger tracks the maker produces two `LMP0` parts. Import reassembles and verifies the track on the startup disk. Playback prepares a separate memory segment. The callback does no disk I/O. [media.py](tools/media.py) implements an independent reader. The tests use synthetic data.

[agent.py](songs/agent.py) assembles the project’s earlier PCM consumer. [meter.py](songs/meter.py) adds periodic readiness observations. [volume.py](songs/volume.py) adapts the completion path and creates five nonlinear gain tables. The raw sample feeds the running check, while the table output feeds the DAC. Silent is an application choice that prevents starting playback.

## Why the alarm can run behind LisaWrite

1. The foreground prepares two pages and validates the mapping. With exactly two pages no further refill is needed. For longer tracks the driver freezes the segment, records the bounded address and stages page 3. The state belongs to the device.
2. [alarm.s](driver/alarm.s) routes function 17 separately from ordinary control. It checks the device, signature, owner, alarm ID, active state and remaining budget. The project requests the next clock tick, about 20 ms in this setup. That is a scheduling target, never a hard latency guarantee.
3. [stream.s](driver/stream.s) bounds each coded page and expands its 32 groups of eight deltas. A −16 code consumes a literal. A page must exhaust the correct number of literals and pass the prefix check.
4. [pump.s](driver/pump.s) alternates odd and even pages. The expected token is `1 + ((page − 1) mod 254)`. If the previous page is still owned, wait for a later tick. When free, write and read back the high byte of each of 256 words, check state again, then publish and verify the token. An unexpected token or echo failure ends the attempt.
5. After publishing the final page, the driver releases the memory lock. The card may still be playing. Foreground join returns the alarm and verifies the final state and restoration.

**Hardware result.** In a P05I r2 test on a stock 5 MHz Lisa 2/5 with 2 MB, all 2,968 pages played while the tester edited in an already-open LisaWrite document. A separate cold launch during a large recording waited until playback ended. An included song allowed launching and typing during playback. The tests cannot separate the effects of memory, I/O and scheduling.

The beta assumes a backed-up LOS 3 volume on X/ProFile `#11`, idle LisaDAC in slot 1 (128), Sapient parallel card in slot 2 (2) and empty slot 3 (0). Preferences can reset the card. Only attempt a restart after an explicit verified release. If status is **Unverified**, leave the machine powered and player open.
