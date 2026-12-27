# How Odyssey XL kept the LisaDAC playing at six frames per second

*Apple Lisa / Macintosh XL · Development note · Odyssey XL P06D27, Streamlined Flight*

The starship kept flying after the sound stopped. That was the most useful clue from the early Odyssey XL tests. The animation could run on its own. The LisaDAC could play audio on its own. Put the two together and sometimes the screen was the only thing still moving.

To see why this was a difficult pairing, consider two numbers from the working build. The Mac XL finished a frame roughly every **167 milliseconds**. The sound card needed another page of samples about every **22.5 milliseconds**. Waiting until the next frame to feed the card would miss several deadlines.

## Two processors, two pages

[LisaVox XL](lisavox-xl/HISTORY.md) had already given us a repeatable test. Its Overtones program combined music, deliberate quiet intervals and test signals in a single 8-bit mono stream. Odyssey used the same material so that changes to the flight code could be judged against a known sample count and checksum.

On the LisaDAC, a custom Z80 program plays alternating 256-byte pages at a nominal 11,370 samples per second. The Mac XL’s 68000 fills both pages before playback starts. Then the processors take turns using each page.

1. The Z80 finishes page A, clears its ownership byte and starts playing page B.
2. The 68000 sees the zero byte and writes the next 256 samples into page A.
3. The 68000 checks that the page is still free, writes a sequence number and reads it back. Only then does it advance the source pointer.
4. When the Z80 needs page A again, it checks for the expected number. The same process repeats with page B.

**The key was to give the audio code opportunities to run inside a frame.** For example, when the renderer erases the previous ship and scenery, it restores up to 96 spans of background at a time. Between batches it checks the clock. If enough time has elapsed, the 68000 checks whether the card needs another page.

## What changed between builds

| Build | Experiment | Evidence |
| --- | --- | --- |
| P06D26 | Drop the readback of every individual sample. Retain write pacing, page checks and the Z80’s final checksum. | The Mac XL completed 302 frames at a displayed 3.8 fps. |
| P06D27 | Cut the normal moving star paths from 216 to 108, keep all 24 distant lights, fix the planet in place and move the moon less often. | The same scripted test completed 478 frames at a displayed 6.0 fps. |
| P06D28 | Restore the autonomous flight sequence and measure each scene separately. | The Mac XL completed 457 frames at 5.7 fps with zero audio underruns. The new route changes the workload. |

P06D27 delivered **176 more frames, a 58% increase** over the same audio program. The archived sample data, Z80 program generator and host refill source match byte for byte across all three builds. The comparison measures the combined effect of the sky changes. It cannot tell us how much each change contributed.

## Reading the Mac XL’s report

The photographed P06D27 run used a 16 MHz XLerator with 16 MiB of fast RAM, 2 MiB of Lisa RAM, a 68882, the 608 × 431 display and a LisaDAC 1.1 in slot 3. The program ran directly from BLU, outside MacWorks and the Lisa Office System.

| Report field | Screen value | Interpretation |
| --- | --- | --- |
| PAGES PUBLISHED / PLAYED | `0DE2 / 0DE2` | The host supplied 3,554 pages and the card consumed all of them. |
| REFILLS | `0DE0` | The host filled 3,552 pages during playback. Two were already on the card. |
| FINAL SAMPLES | `0DE200` | 909,824 samples, about 80.02 seconds including diagnostics. |
| SUM ACTUAL | `EABD` | The playback checksum matched the expected value. |
| UNDERRUNS / LATE | `0 / 0` | The card reported no missing pages. The host recorded no missed deadlines. |
| ALL FRAMES | `01DE` | 478 completed frames. |
| T1 FIX | `1` | The host recorded one timer correction. Treat its timing estimates as approximate. |

The distinction between completion and correctness matters. In a software test we deliberately damaged a transfer. The Z80 still reached the end and signaled completion, but the checksum caught the error. Dropping the per-sample readback saved work at the cost of losing the exact location of a bad byte. A matching checksum alone cannot rule out every error.

This run demonstrated simultaneous animation and sampled playback for one complete test on this machine. Flight sound effects were disabled. The earlier stalls remain a separate question, and longer runs are needed to establish endurance.

### What happened on longer flights?

The [Odyssey XL development history](HISTORY.md#p07a-to-p07m--what-a-short-run-missed) picks up the endurance tests. The [Macintosh XL reports](SOURCES.md) show how the player recovered when the card stopped returning pages.

## Where to look in the archive

- In the P06D27 source, follow `.restore_batch` in `game/render.s` through `aw_clock_pulse` in `game/timing.s` to `slot_poll`, `dac_service` and `refill` in `platform/flight_io.inc`. The card side is in `music/agent.py`.
- The P06D27 hardware readings come from `CRT_20261223_225124.jpeg`. The P06D27 README records the P06D26 baseline. The validation notes separate the model’s fault tests from the hardware results.
- For the card’s MacWorks origins, reproduction schematics and original designer Daris A. Nevil’s commentary, see [warmech’s LisaDAC hardware archive](https://github.com/warmech/lisa-lisadac).

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../ATTRIBUTION.md)
