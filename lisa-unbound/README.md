# Lisa Unbound · Macintosh XL

[Read the complete history](HISTORY.md) · [Open the 18-page PDF](Lisa_Unbound_Development_History.pdf) · [Inspect the evidence](SOURCES.md)

![The rotating Lisa wordmark running on Justin’s Macintosh XL in 04AU](figures/04au-script.jpg)

Lisa Unbound set out to see what a Lisa could draw before an operating system took over. On December 13, 2026, the first diagnostic found the screen. By December 16, the Macintosh XL could run five live scenes, play them again and launch an arcade game from the results screen.

## Follow the experiments

| Builds | Milestone |
| --- | --- |
| [01–03F](HISTORY.md#0103f--the-crash-inside-the-crash-handler) | A failed BLU checksum and a fault handler that could crash itself. |
| [03G–03M](HISTORY.md#03g03m--when-ffff-meant-success) | How a standalone program reached and restored 16 MiB of XLerator RAM one bank at a time. |
| [03N–03S](HISTORY.md#03n03q--a-division-before-the-curtain-rose) | The 68882’s first arithmetic checks, then [three versions of the same torus](HISTORY.md#03q03s--the-same-turn-at-three-speeds). |
| [03T–03W](HISTORY.md#03t03w--a-souvenir-becomes-the-finale) | How a Lisa poster and a lucite cube changed the show. |
| [03X–04F](HISTORY.md#03x04f--a-sound-cards-first-quiet-reply) | LisaDAC identification, a silent Z80 handshake, a quiet beep and a working power switch. |
| [04G–04AC](HISTORY.md#04g04p--the-pop-the-checksum-missed) | Buffer refills, a pop and [a timeout with screen updates disabled](HISTORY.md#04q04ac--the-sound-stopped-on-a-still-screen). |
| [04AD–04AL](HISTORY.md#04ad04ai--what-fit-inside-two-kilobytes) | A self-contained player, the recovered 04AF binary and [the limit of the four-scene success](HISTORY.md#04aj04al--the-970-frames-after-the-music). |
| [04AM–04AR](HISTORY.md#04am04ar--what-a-silent-card-could-still-tell-us) | The full renderer and a soundtrack that ended early. Why testing paused. |
| [04AS–04AV](HISTORY.md#04as04au--finding-the-right-shape-for-the-lisa) | A bending surface, a workstation, a handwritten signature and ray-traced spheres. |
| [04AW–04AZ](HISTORY.md#04av04ax--the-other-key-on-the-results-screen) | Replay, a hidden game and [the latch that fooled the timing model](HISTORY.md#04ay04az--a-pulse-the-lisa-remembered). |

## The final build

[The five scenes](HISTORY.md#04az--five-scenes-and-one-more-surprise) are **First Light**, **Warp Drive**, **Solid State**, **Lisa by Design** and **Lisa Script**. The first four run for 256 frames each. The signature turns through 64 more. The demo is silent. Only the hidden game uses the built-in speaker.

At the report, **R** plays the demo again and **G** opens Lisa Defender. Use **A/J** for left, **D/L** for right, **Space** to start or fire, **P** to pause and **Q** to return.

## The machine

Justin Ried’s square-pixel Macintosh XL has 3A ROMs, 2 MiB of Lisa RAM, a modified 16 MHz XLerator, 16 MiB of fast memory, a peripheral 32 MHz 68882 and a 608 × 431 monochrome screen. BLU 0.9 loaded the standalone 68000 program over a serial link. The stock Lisa and standalone boot disk remained development goals.

For later work, see the [Vortex XL memory experiments](../vortex-xl/HISTORY.md) and [LisaVox XL listening tests](../odyssey-xl/lisavox-xl/HISTORY.md). This directory contains documentation and still images only. No programs, ROMs, disk images, source packages or audio are distributed here.

[Back to Apple Lisa projects](../README.md)

[Project credits and reuse](../ATTRIBUTION.md) · [License guide](../LICENSE)
