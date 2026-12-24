# Vortex XL · Macintosh XL

[Read the complete history](HISTORY.md) · [Open the 16-page PDF](Vortex_XL_Development_History.pdf) · [Inspect the hardware reports](SOURCES.md)

![Vortex XL Totality title screen with the eclipsed sun and three difficulty settings](figures/p08-title.png)

Vortex XL began with one target directly above a ship. In the first build, holding the fire button should put 100 points on the screen. In the last, the player could fight through four sectors, defeat three guardians and watch a slow-motion replay of the shots that ended each fight.

## Follow the builds

| Chapter | What changed |
| --- | --- |
| [P01 · First playable](HISTORY.md#p01--one-shot-worth-100-points) | Sixteen lanes made a three-dimensional tunnel practical on a one-bit screen. |
| [P02 · Flight notes](HISTORY.md#p02--slow-the-drones-keep-the-controls-quick) | Slower opening drones gave the player time to aim. The ship kept its original response. |
| [P03 and P03B · Graphics tests](HISTORY.md#p03-and-p03b--how-much-motion-could-the-xl-afford) | Moving walls, persistent trails and a deliberately overloaded renderer exposed the cost of copying the screen. |
| [P04 and P04C · Hyperspace](HISTORY.md#p04-and-p04c--the-ghost-was-in-the-drawing-code) | Hyperspace linked the sectors. A controlled comparison isolated the ghost images behind the ship. |
| [P05 · Event Horizon](HISTORY.md#p05--the-warden-shoots-back) | The Warden made the player dodge incoming fire while lining up a shot. |
| [Memory Lab and P06D1](HISTORY.md#p06-memory-lab-and-p06d1--sixteen-megabytes-and-nowhere-to-put-them) · [P06D2](HISTORY.md#p06d2--giving-every-byte-back) | Two diagnostics tested whether the game could borrow and restore every fast-memory bank. |
| [P06 · Binary Eclipse](HISTORY.md#p06--the-machine-remembers-your-last-shots) | Twin wells, Leviathan and the first replays put that memory to work. |
| [Sector Lab and P07 · Event Horizon](HISTORY.md#p07-sector-lab-and-p07--a-moment-to-breathe-before-umbra) | A new way to store flights made room for the Orrery. |
| [P07A and P07B · Playability](HISTORY.md#p07a-and-p07b--a-victory-with-one-shield-left) | Changes to Rift, pulse reserves and the quit key led to a victory with one shield left. |
| [P08 · Totality](HISTORY.md#p08--let-the-sun-show-the-damage) | The eclipse showed the damage to the core. Three difficulty settings left the campaign and scoring intact. |

## The test machine

Justin Ried tested the game on a Macintosh XL with a Sigma Seven Systems XLerator, 16 MHz 68000, peripheral 68882, 16 MiB of fast RAM, 2 MiB of ordinary Lisa RAM, 3A ROMs and a 608 × 431 square-pixel display. BLU 0.9 loaded the game directly. All sound came through the built-in speaker.

[Inside Totality](HISTORY.md#inside-totality--what-fit-inside-62080-bytes) explains how a 62,080-byte download could use the full 16 MiB. [The final run](HISTORY.md#the-last-run--one-shield-again) compares the figures photographed on the XL.

This directory documents the project. It includes no game binaries, ROMs, assembly sources or disk images.

[Back to Apple Lisa projects](../README.md)

[Project credits and reuse](../ATTRIBUTION.md) · [License guide](../LICENSE)
