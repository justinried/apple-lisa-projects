# AetherWing XL

*From the first launch to the docking bay*

Justin Ried · Macintosh XL · December 16, 2026

[Project guide](README.md) · [Illustrated history (12-page PDF)](AetherWing_XL_Development_History.pdf) · [Sources and test records](SOURCES.md)

![The P01 launch prompt and instrument panel on Justin’s Macintosh XL](figures/p01-on-xl.jpg)

*P01’s title on the physical XL, moments before the game exited.*

## The station you could fly through

In the first playable version of AetherWing XL, the largest object in the sky was also the safest. The rotating station gave the pilot a sense of distance and direction. Fly straight at it and the faces would fill the screen, disappear and let the ship pass through unharmed.

Justin Ried wanted a reason to fly there. A damaged ship ought to be able to come in slowly, dock, repair its shields and take on fuel. Miss the bay, though, and a collision ought to hurt.

That request turned a piece of scenery into a destination. Getting there took four builds. The first could draw the cockpit on a real Macintosh XL for just long enough to invite the pilot to press Space. Then it quit on its own.

The photographs in this history show that first launch. The black-and-white captures show what the assembled game drew in software tests. Together they explain how a convincing picture of a working game could precede a playable flight.

### Follow the builds

- [One target in a very large sky](#p01--one-target-in-a-very-large-sky)
- [Which machine drew the frame?](#p01--which-machine-drew-the-frame)
- [The title that dismissed itself](#p01--the-title-that-dismissed-itself)
- [Three reads of a moving clock](#p02--three-reads-of-a-moving-clock)
- [The pilot finally gets a turn](#p02--the-pilot-finally-gets-a-turn)
- [What should the left hand do?](#p03--what-should-the-left-hand-do)
- [A reason to leave the fight](#p04--a-reason-to-leave-the-fight)
- [Where a landing becomes a collision](#p04--where-a-landing-becomes-a-collision)
- [Why launch needs a fresh keypress](#p04--why-launch-needs-a-fresh-keypress)
- [What the four builds establish](#flight-log--what-the-four-builds-establish)

## P01 · One target in a very large sky

*Orbital intercept*

Justin chose the more ambitious of the space-game ideas. He liked the freedom of flight in *Elite*, *Starglider 2* and *Frontier: Elite II*. AetherWing would put the player inside a cockpit, with a mouse to steer, instruments to read and actual three-dimensional objects to fly around. Planetary descents and canyon pursuits could wait. The first mission needed one interceptor.

![Interceptor above the reticle with the larger rotating station to its left](figures/p01-combat.png)

*P01 in the software test. The station is on the left. The small pointed ship near the reticle is the target. The radar below shows both objects.*

### How to score a hit

The enemy follows a repeatable patrol. Pressing fire asks where its center projects on the screen at that instant. The target has to be visible, between 40 and 5,000 units deep and within 28 pixels of the sight on each axis. The sight sits at (304, 170), above the instrument panel. The two streaks from the cockpit show the shot. There is no projectile to lead.

A hit removes ten points of hull and earns 100 points. Ten hits finish the fight and a 500-point bonus brings the score to **1,500**. The enemy can strike back when it is visible and close enough. That gives the pilot a reason to watch the shield gauge even while the reticle is perfectly steady.

## P01 · Which machine drew the frame?

*Building the cockpit*

The Macintosh XL ran the game directly. Basic Lisa Utility (BLU) 0.9 received a raw 68000 program over the serial link and started at the first byte. Python had already prepared the meshes and lookup tables on the development computer. Once the pilot turned, the Lisa had to work out what the new view looked like.

The modified XLerator carried a 16 MHz 68000, a 32 MHz 68882 floating-point unit and 16 MiB of fast RAM. P01 borrowed a tested 512 KiB window. It adapted Lisa Unbound 04AW’s memory setup, guarded device access, font, reporting and arithmetic routines. The encounter and its renderer were new.

<a href="figures/p02-combat.png"><img src="figures/p02-combat.png" width="49%" alt="P02 with the 68882 active in the cockpit readout"></a> <a href="figures/p02-cpu_fallback.png"><img src="figures/p02-cpu_fallback.png" width="49%" alt="P02 instrument panel identifying the CPU fallback path"></a>

*Two P02 validation frames exercise the original camera design. The MATH field identifies the 68882 path on the left and CPU fallback on the right. The poses differ.*

### Splitting the arithmetic

The CPU moves the ship with integer lookup tables. Once per drawn view the game can ask the 68882 for the camera’s sines and cosines through peripheral registers. A failed exchange leaves a CPU path available. The pilot can keep flying.

The renderer projects vertices, sorts faces approximately and fills triangles with repeating black-and-white patterns. A fast copy of the previous image lets it send changes to the 608 × 431 display in ordinary Lisa RAM. The screen lights a zero bit, so the final writes invert the game’s bright pixels. Faces that cross the near plane simply drop out. Up close, that shortcut is easy to see.

## P01 · The title that dismissed itself

*First hardware run*

Justin’s recording begins at BLU. The XL prepares memory, draws the starfield and instruments, and puts up its invitation to launch. By the next part of the clip the cockpit has given way to a diagnostic report. Justin had pressed nothing.

<a href="figures/p01-exit.jpg"><img src="figures/p01-exit.jpg" width="49%" alt="P01 exit report on the CRT with first error 00000035"></a> <a href="figures/p01-memory.jpg"><img src="figures/p01-memory.jpg" width="49%" alt="P01 memory and faults report with zero worker faults and ten verified vectors"></a>

*Both pages photographed on the XL after P01 exited. FIRST ERROR is 00000035 in hexadecimal. The second page reports zero worker faults.*

The report was reassuring in one respect. The program had given back 524,288 bytes of fast RAM, restored 1,024 mapping tags and verified ten exception vectors. It had reached its own exit path. A photograph of a blank screen would have left considerably more room for speculation.

### What 35 could tell us

The number was a catch-all for a failed host operation. The same route that read the controls also had to sample the clock. A failure there could end play even if the pilot never touched the keyboard. By the time the results were ready, the information that separated those possibilities had been lost.

The new game had inherited this machinery from a particular snapshot of Lisa Unbound. In that version, the demo’s hidden game, Lisa Defender, had also shown its title and dropped back to the results with error 35. Work on that problem had continued while AetherWing was taking shape.

> The two titles failed alike. The surviving report cannot identify the exact cause of the P01 exit.

## P02 · Three reads of a moving clock

*Timing*

Justin had saved Lisa Unbound 04AZ and confirmed that Lisa Defender could launch. The copy of the demo inside the source package matched the separately saved binary byte for byte. That gave AetherWing a working reference even after the original demo conversation was lost.

A 16-bit counter in the Lisa’s Versatile Interface Adapter (VIA) counts down while the CPU reads it a byte at a time. Read the high byte, then the low byte, then the high byte again. If the two high bytes disagree, try again. P01 put a separate fault guard around each read. With enough delay the counter could cross a boundary on every attempt.

| Modeled timer rate | P01 failures | P02 failures | Longest P02 read |
| --- | --- | --- | --- |
| 500,000 Hz | 4 of 5 | 0 of 5 | 4 E-clocks |
| 625,000 Hz | 4 of 5 | 0 of 5 | 5 E-clocks |
| 1,273,400 Hz | 4 of 5 | 0 of 5 | 9 E-clocks |
| 1,600,000 Hz | 4 of 5 | 0 of 5 | 11 E-clocks |
| 2,500,000 Hz | 4 of 5 | 0 of 5 | 17 E-clocks |

Each row compares one run with no added waits and four with simulated delays at different clock phases. The test called the actual sampler in each binary. P01 passed all five undelayed runs and exhausted its retries in all twenty delayed runs. P02 took the three readings together inside one guard. It passed all 25.

### A second change from the demo

P02 also learned to reset the video-retrace latch before counting each new event. Nine timestamps bracketed eight periods against a nominal 60 Hz display. The first detailed error, stage and raw timer bytes now survived cleanup. These changes came across together, so even a successful flight could not isolate which one had mattered on Justin’s board.

## P02 · The pilot finally gets a turn

*Flight test*

Justin confirmed that P02 played well on the physical Lisa. For the first time the useful question was how the ship felt to fly. The title stayed out of the way long enough for him to make a choice about the controls.

![P02 pause panel above the navigation instruments](figures/p02-paused.png)

*The P02 pause screen in a software test. The instruments hold their last values while the game waits for the pilot to resume.*

### Reading the instruments

The small FRAME field looks like an obvious place to check speed. It shows the low 16 bits of the previous frame’s elapsed timer count in hexadecimal. The full report keeps a wider count and separates geometry, raster work and transfer to the screen.

The distinction matters when a single drawing takes longer than a whole timer cycle. P02 samples inside long transfers, instrument drawing and floating-point exchanges as well as between rendering stages. Adding those shorter intervals lets the game measure a frame across a wrap. It can only do that while each gap stays below 65,536 timer ticks.

The simulation aims for 50 updates per second and limits catch-up to five updates at a time. A slow drawing can cover several updates. The physical confirmation establishes playability. It supplies no calibrated frame rate or speaker measurement.

## P03 · What should the left hand do?

*Flight controls*

P02 allowed two steering layouts as well as relative mouse input. Justin wanted to try a different arrangement. P03 put yaw on B and M, pitch on H and N, and thrust on S and X. Since X now reduced thrust, C became the key that returned the view to center.

<a href="figures/p03-title.png"><img src="figures/p03-title.png" width="49%" alt="P03 instructions showing B and M, H and N, and S and X"></a> <a href="figures/p04-title.png"><img src="figures/p04-title.png" width="49%" alt="P04 instructions returning to A D W S and adding I and K"></a>

*The two successive title cards in the test captures. The pitch and yaw instructions change, and the last version puts thrust on I and K.*

| Build | Yaw | Pitch | Thrust | Center |
| --- | --- | --- | --- | --- |
| P01 and P02 | A/D or J/L | W/S or I/K | E/C | X |
| P03 | B/M | H/N | S/X | C |
| P04 | A/D | W/S | I/K | C |

This was a useful experiment precisely because it changed so little else. The P03 test suite exercised opposing keys released in different orders and checked that the old aliases really were gone. The game kept the repaired clock, station geometry, camera and combat rules. P03 and P02 even occupied the same 260 transfer blocks.

The P04 handoff records P03 as playable. Justin wanted A/D and W/S back, with I for more thrust and K for less. He kept C to center. His other request had a much larger consequence. The rotating object he could fly through should become a place to repair and refuel.

## P04 · A reason to leave the fight

*Navigation*

The P04 cockpit gained two small labels. **FUEL** gave the ship a limit. **BAY** gave the pilot somewhere to go about it. The station is at (−700, 0, 3200) in a flight volume bounded at ±6,000 on each axis. Pointing straight ahead from the origin would carry a ship past the right side of the berth.

![P04 pilot view with the bay marker to the left of the interceptor and fuel at 03E8](figures/p04-combat.png)

*P04’s test view. BAY is attached to the station. The figure beside FUEL reads 03E8, hexadecimal for a full reserve of 1,000 units.*

### A throttle with a cost

Holding I or K changes thrust one step every fourth simulation tick, between zero and twelve. The game resolves that speed along the current heading and pitch. It does not keep a separate drifting velocity. A pilot can cut thrust and stop to line up an approach.

While powered, the reserve drops by one unit on every tenth simulation tick. At the intended 50 ticks per second that is five units a second, or about 200 seconds on a full tank with continuous thrust. A higher setting buys more distance per unit of fuel. The tradeoff appears on approach, where the bay will only accept a slow ship.

At zero fuel the throttle falls to zero. A pilot stranded away from the station can restart the encounter with R.

## P04 · Where a landing becomes a collision

*Station contact*

The station turns, but its berth holds still. The code checks a small space in front of the hull before it checks the hull itself. That order settles an interesting case. At Z = 2760, a ship can be in both volumes at once.

![Top view of the fixed capture corridor at Z 2600 through 2760 and the padded hull reaching Z 3640](figures/berth.png)

*Plan view derived from the P04 contact routine. The green area ends exactly where the padded hull starts. The same ±70 tolerance applies above and below the berth.*

For a clean approach, bring X within 70 units of −700 and Y within 70 of zero. Face forward within 11.25° on both axes. Reduce thrust to 0, 1 or 2 and enter the interval from Z = 2600 through 2760 with the docking delay clear. **C straightens the ship. It cannot move it sideways into the bay.**

At the shared boundary, a qualifying ship docks. Keep exactly the same position and raise thrust to three, and the hull test wins instead. The game restores the previous position, cuts thrust and takes 20 shield points. A 25-tick delay prevents repeated charges on successive updates. A hit that exhausts the shield ends the flight.

The collision surface is a fixed box extending 440 units from the station center in each direction. It is deliberately generous around the rotating faces. A step of at most twelve units cannot carry the ship through the entire box between checks.

## P04 · Why launch needs a fresh keypress

*Service and departure*

Once the bay accepts the approach, it places the ship at (−700, 0, 2700), clears thrust and cancels the shot flash. The station fills the windshield. Firing and enemy attacks stop. The shield rises by one point each update and fuel by five, up to 100 and 1,000 respectively.

![Station hull filling the window during repair and refueling at the berth](figures/p04-docked.png)

*The docked test state. The message runs along the top of the hull. FUEL reads 020D, or 525 units. This capture starts from a deliberately prepared approach.*

The pilot may already be holding I when the bay takes over. If the game read that held key as a launch request, the ship could depart before the pilot saw it dock. The contact code clears the press. Release I, then tap it again when ready to leave.

The game sets Z to 2500, turns the ship half a revolution, levels the nose and applies one step of thrust. A 100-tick delay keeps the berth from grabbing the ship again. The enemy also waits 100 ticks before its next attack opportunity.

The validation suite placed the ship near these events to test capture, service, departure, collisions, fatal damage and fuel exhaustion. It left one question for a human pilot. Can the pilot read the cue, slow down and line up this small target while the enemy is still firing?

## Flight log · What the four builds establish

*Sources and limits*

| Build | Bytes | Blocks | Best surviving evidence |
| --- | --- | --- | --- |
| P01 | 31,616 | 247 | Title and error 35 on the XL |
| P02 | 33,280 | 260 | Justin confirmed playable flight |
| P03 | 33,280 | 260 | Playable per the P04 record |
| P04 | 34,048 | 266 | Station tested in software |

The original delivery used 128-byte XMODEM blocks. P04 added six blocks to P03. That small change gave the station a role in the game, from the first sign of damage to a safe return to combat.

<a href="figures/p01-defeat.png"><img src="figures/p01-defeat.png" width="49%" alt="Shields lost and flight terminated in the P01 test"></a> <a href="figures/p01-victory.png"><img src="figures/p01-victory.png" width="49%" alt="P01 victory menu over two laser traces"></a>

*Two P01 test captures. The original mission could already reach defeat and victory in software when the physical title still dismissed itself.*

### How to read the record

The four source and validation packages preserve the release notes, assembly, test cases and build identities. The December 16 recording and two report photographs anchor P01. Later project notes record the successful flights. A statement that a release was awaiting its first run describes the moment it was packaged. The next checkpoint sometimes supplies that result.

The P04 record includes 54,788 kernel checks, two full-program control cases and a clean rebuild that reproduced 30 outputs. Musashi executed 68000 instructions with modeled peripherals. No preserved flight establishes a complete human approach and departure on the physical XL. The pilot’s route on the preceding pages follows the code.

The companion source notes identify the captures, timings and checks for each build. The next useful evidence would be one uninterrupted flight from the initial intercept to a repaired ship leaving the bay.

---

[Project guide](README.md) · [Illustrated history (12-page PDF)](AetherWing_XL_Development_History.pdf) · [Sources and test records](SOURCES.md) · [Apple Lisa projects](../README.md)

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../ATTRIBUTION.md)
