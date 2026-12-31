# LisaMusic Developer Source Release

**How does a Pascal application on an Apple Lisa get a new hardware driver to answer a request?** Start with a four-letter reply. Once you can get `PONG` back from a real Pascal driver entry point, follow the same path through the music player.

[Native driver guide](DRIVER.md) · [Printable guide (PDF)](LisaMusic_Driver_Guide.pdf) · [Build instructions](BUILD.md) · [Playback and import](PLAYBACK.md) · [Validation](TESTS.md) · [Credits and terms](NOTICE.md)

## Start here

| What you have | First step | What you get |
| --- | --- | --- |
| Just a browser | [Read the illustrated driver guide](DRIVER.md) or open [the registration walkthrough](lab/registration.html) locally | Step through real traces recorded with simulated OS replies. No installation needed. |
| Python 3 and Free Pascal | Run `python3 lab/run.py` here | A call from [CLIENT](lab/CLIENT.TEXT) to [HELLO](lab/HELLO.TEXT), then 17 decisions from LisaMusic’s registration code |
| Lisa driver support files | [Cross-compile the lab](BUILD.md#link-the-lab) | A one-segment native driver and a separate application unit |
| The beta disk or Apple support files | [Rebuild the player](BUILD.md) | Check the original five resources or build an installer on your own blank |

The exercises need no LisaDAC, Lisa ROM, emulator or running Lisa. Try changing `PING` in the **client only** and run the exercise again. Which side spots the mismatch? Restore the file before rebuilding.

## Follow one request into LisaMusic

1. [ULMSND.TEXT](player/ULMSND.TEXT) contains `InspectKit`, `LMInstall`, `Connect` and `SendPkt`. Find the point where a file becomes a live device.
2. [LDPSD.TEXT](driver/base/LDPSD.TEXT) accepts a Pascal `param_ptr`. Its `Driver` and `lcCtl` functions are the original ownership and command layer. See [the final composition](tools/compose.py) before interpreting an old bench command.
3. [driver.s](driver/driver.s) and [reopen.s](driver/reopen.s) add real playback and repeat use. [alarm.s](driver/alarm.s), [stream.s](driver/stream.s) and [pump.s](driver/pump.s) serve imported recordings while another tool has the keyboard.
4. [FinishOne and DropClean](player/ULMSND.TEXT) verify the outcome before the player announces that the card is available again.

**Scope.** This is a source companion to LisaMusic Beta 2, build P06A2. The teaching driver is separate and has never been installed on a Lisa. The release includes code, editable scores and host tests. Apple’s tools, system files, template media, generated disks and personal recordings stay outside this tree. See [the player page](https://github.com/justinried/apple-lisa-projects/tree/main/lisamusic) for the public beta and LisaList2 distribution.

**Before working on hardware** use a recoverable copy of the boot volume. The beta assumes a specific slot layout and overwrites all 2 KiB of LisaDAC SRAM during playback. Keep Preferences closed. If LisaMusic displays **Unverified**, leave it open with power on, record the step and OS code, and seek help before another operation.
