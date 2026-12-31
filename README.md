# Apple Lisa Projects

**Justin Ried · 2026**

What can an Apple Lisa do with a faster processor, a sound card or a different way of drawing the screen? How do you get the result onto a disk it can boot? These seven development histories follow the experiments from the first builds through the failures and fixes, with photographs and measurements from the machines.

Justin Ried directed the projects, tested successive builds on his Mac, Apple Lisa and Macintosh XL, and reviewed the results. OpenAI’s ChatGPT helped write and debug code, design tests, analyze results and draft the documentation.

If you try an experiment on a different Lisa, please share what you find. When sharing an original history, photograph or chart, credit Justin Ried and link to the source and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

[How to give credit](ATTRIBUTION.md) · [Community acknowledgments](ATTRIBUTION.md#acknowledgments) · [Licenses and exceptions](LICENSE)

## LisaMusic · Lisa Office System 3

Justin clicked Play, brought LisaWrite to the front and kept typing. The entire 1:40 recording played without a skip. [**LisaMusic Beta 2**](lisamusic/) pairs a native player with a new configurable driver for the LisaDAC. This beta checks a specific three-slot configuration.

- [Hardware checklist and installation](lisamusic/README.md) · [Getting Started (PDF)](lisamusic/LisaMusic_Getting_Started_P06A2.pdf)
- [How playback works, hardware tests and LisaList2 package checksums](lisamusic/SOURCES.md)
- [Write a native configurable driver for Lisa Office System](lisamusic/developer/DRIVER.md) · [Source and hands-on lab](lisamusic/developer/)

## Lisa Unbound · Macintosh XL

A wireframe torus took about 44 seconds to turn through 256 views. Two builds later the same sequence took about 13 seconds. The camera caught the difference, and the saved frames show what stayed the same.

[**From First Light to Lisa Defender**](lisa-unbound/HISTORY.md) follows the XLerator memory tests, the first live 68882 graphics, the LisaDAC experiments and the arcade game hidden behind the results screen.

- [Illustrated development history (18-page PDF)](lisa-unbound/Lisa_Unbound_Development_History.pdf)
- [Scene guide and build index](lisa-unbound/README.md)
- [Hardware evidence and source notes](lisa-unbound/SOURCES.md)

## Odyssey XL · Macintosh XL

The music stopped. The starship kept flying. At first that meant a failed test. Then Justin took out his camera to see how quickly the music would come back.

[**The ship kept flying**](odyssey-xl/HISTORY.md) follows a silent fighter through the first continuous LisaDAC flights, a belt of tumbling asteroids and eight deep skies. It ends with Odyssey XL 1.0 booting directly from an X/ProFile.

- [Illustrated development history (20-page PDF)](odyssey-xl/Odyssey_XL_Development_History.pdf)
- [Build index and flight controls](odyssey-xl/README.md)
- [Macintosh XL photographs, measurements and release checks](odyssey-xl/SOURCES.md)

## Odyssey XL · LisaVox XL

LisaVox XL began with a question for the Odyssey XL spaceflight demo. Could a Macintosh XL play a clear soundtrack while its 68000 drew the next frame?

[**From hiss to Overtones**](odyssey-xl/lisavox-xl/HISTORY.md) follows ten experiments on the Mac XL, from a one-bit speaker to a custom Z80 player on the LisaDAC. Each chapter explains what we tried, what we heard, and why we changed course.

- [Illustrated history (16-page PDF)](odyssey-xl/lisavox-xl/LisaVox_XL_Development_History.pdf)
- [LisaDAC playback and recording guide](odyssey-xl/lisavox-xl/README.md)
- [Session charts and source notes](odyssey-xl/lisavox-xl/SOURCES.md)
- [Measurements and Python calculations](odyssey-xl/lisavox-xl/data/README.md)
- [How Odyssey XL kept audio playing during flight](odyssey-xl/Odyssey_XL_LisaDAC.md)

The tests used a square-pixel Macintosh XL with a 16 MHz XLerator and, from P05 onward, a LisaDAC 1.1 in slot 3. The results describe this configuration. The documentation includes measurement data and excludes music, ROMs and program binaries.

## TETRIS · Lisa Office System 3

A warning appeared during a long game. When Justin dismissed it, the Lisa seemed to replay his moves at high speed. TETRIS had no replay feature. What had QuickPort been saving?

[**Two versions of TETRIS**](tetris-los3/HISTORY.md) follows the game from Pascal Workshop on a Lisa 1 to two Office System releases on the Lisa 2/5. The Native ToolKit rewrite borrowed a drawing trick from QuickPort to keep the keyboard responsive on a 5 MHz Lisa.

- [Illustrated development history (PDF)](tetris-los3/TETRIS_Development_History.pdf)
- [Compare the two releases](tetris-los3/README.md)
- [Source files, hardware tests and LisaList2 references](tetris-los3/SOURCES.md)

## AetherWing XL · Macintosh XL

In the first playable version, you could fly right through the largest object in the sky. Justin wanted to land there instead.

[**From the first launch to the docking bay**](aetherwing-xl/HISTORY.md) follows a one-on-one space battle through four builds. It traces an early exit to the same part of the code used by Lisa Defender, then shows how a landmark became a repair and refueling station.

- [Illustrated development history (12-page PDF)](aetherwing-xl/AetherWing_XL_Development_History.pdf)
- [Pilot reference and build index](aetherwing-xl/README.md)
- [Hardware photographs and test records](aetherwing-xl/SOURCES.md)

## Vortex XL · Macintosh XL

The first test was worth 100 points. Hold the fire button and hit the drone directly ahead. By the time Justin beat the Orrery on the disk version, those same 100 points were all that stood between him and a perfect score.

[**From the first shot to Lightspeed**](vortex-xl/HISTORY.md) follows a native 68000 tunnel shooter from P01 to 1.0 Final. A ghost ship led back to four old drawings. A slow shutdown led to a faster start. Between them came a way to replay the last shots of a fight on a one-bit screen.

- [Illustrated development history (20-page PDF)](vortex-xl/Vortex_XL_Development_History.pdf)
- [Build index and test machine](vortex-xl/README.md)
- [CRT photographs, scores and source notes](vortex-xl/SOURCES.md)

## X/ProFile Utility · macOS

The backup was the right size. Its checksum had changed. Every block of both virtual disks still matched the original. Where had the 415 changed bytes gone?

[**The 415 bytes that changed**](xprofile-utility/HISTORY.md) follows a Terminal backup through the first two-disk boot on a Macintosh XL and the Mac app that could compare each disk separately. One more problem surfaced after notarization. The app opened normally, but Gatekeeper blocked the helper it needed to read a card.

- [Illustrated development history (13-page PDF)](xprofile-utility/XProFile_Utility_Development_History.pdf)
- [Build index and switch settings](xprofile-utility/README.md)
- [Community 1.0 · LisaList2 R2 release and checksums](xprofile-utility/RELEASE.md) · [Getting Started (PDF)](xprofile-utility/XProFile_Getting_Started_1_0_LisaList2.pdf)
- [LisaList2 announcement and discussion](https://lisalist2.com/index.php?topic=934.0) · [How the Gatekeeper issue was resolved](xprofile-utility/HISTORY.md#gatekeeper-blocked-the-card-helper)
- [Sector comparison, hardware tests and sources](xprofile-utility/SOURCES.md)

This independent utility is free to the Apple Lisa community. Please take support questions to [LisaList2.com](https://lisalist2.com/). Sigma Seven Systems Ltd. does not provide support for the utility.
