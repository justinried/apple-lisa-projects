# Vortex XL · Macintosh XL

[Read the complete history](HISTORY.md) · [Open the 20-page PDF](Vortex_XL_Development_History.pdf) · [Inspect the hardware reports](SOURCES.md)

![Vortex XL 1.0 Final menu showing the orbiting rings, detected XLerator configuration and three difficulty choices](figures/final-menu.png)

The first target was waiting directly above the ship. Vortex XL grew into four sectors, three guardians and a slow-motion replay of the player’s last shots. The last big performance improvement came between games. After spending nearly a minute drawing the scenes, the XL could keep them ready for another run.

For the last serial build, start with [Totality](HISTORY.md#p08--let-the-sun-show-the-damage) and its [original title screen](figures/p08-title.png). For the move to the internal X/ProFile, jump to [the two waits](HISTORY.md#p09--two-waits-on-the-same-screen).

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
| [P08 Direct Boot and P09](HISTORY.md#p09--two-waits-on-the-same-screen) | A one-sector loader brought the original game to CompactFlash. Odyssey XL’s illustrated progress bars showed where the time went. |
| [P10 · Lightspeed](HISTORY.md#p10--what-the-power-switch-taught-us) | A dedicated cold boot changed what the game had to give back at shutdown. The same disk could adjust to the available fast RAM. |
| [P10 · Two runs](HISTORY.md#p10--one-drone-short) | The CRT reports show what happened in Rift and what it took to finish Umbra with six shields left. |
| [1.0 RC1 and Final](HISTORY.md#10--one-more-game) | Both endings tell the player how to try again, reach the menu or shut down. Two routes reuse the prepared graphics. |

## The test machine

Justin Ried tested Vortex XL on a Macintosh XL with a Sigma Seven Systems XLerator, 16 MHz 68000, peripheral 68882, 16 MiB of fast RAM, 2 MiB of ordinary Lisa RAM, 3A ROMs and a 608 × 431 square-pixel display. Sound came through the built-in speaker. The original builds arrived over a serial cable through BLU 0.9. The disk builds started from the internal X/ProFile.

**P10 and 1.0 require a cold boot.** The memory probe can destroy old fast RAM contents even if startup fails. Never launch the disk payload from BLU or MacWorks. The [hardware notes](SOURCES.md#where-the-hardware-record-ends) distinguish the tested RC1 configuration from the additional profiles covered in software.

## Playing 1.0

| Action | Keys or mouse |
| --- | --- |
| Start at the menu | **1** Easy (7 shields, 5 pulses), **2** Normal (5, 3), **3** Hard (3, 1). Space or click starts Normal. |
| Steer · Pulse | Move the mouse or use **A / D** or **J / L**. Press **S** or **K** for a pulse. |
| Fire · Skip | Hold Space or the mouse button to fire. Tap either to skip an introduction or replay. |
| Pause · End a run | **P** pauses or resumes. Press **Q** after pausing to end the run. **Q** alone during combat has no effect. |
| Play again | **R** during play restarts at the current difficulty. At either ending, Space or click retries it and **1–3** selects a new run. |
| Return to the menu | At either ending press **M**, or **Q** for the thank-you screen followed by **R**. |
| Diagnostics · Power | **D** at the thank-you screen opens the reports. **R** there rebuilds the graphics. The front switch shuts down from either ending, the thank-you screen or diagnostics. |

[Inside Totality](HISTORY.md#inside-totality--what-fit-inside-62080-bytes) explains how a 62,080-byte download could use the full 16 MiB. [The two startup recordings](SOURCES.md#timing-the-two-starts) show what changed on disk.

This directory documents the project. It includes no game binaries, ROMs, assembly sources or disk images.

[Back to Apple Lisa projects](../README.md)

[Project credits and reuse](../ATTRIBUTION.md) · [License guide](../LICENSE)
