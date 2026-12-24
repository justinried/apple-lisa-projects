# Lisa Unbound

*From First Light to Lisa Defender*

Justin Ried · Macintosh XL · December 13–16, 2026

[Project guide](README.md) · [Illustrated history (18-page PDF)](Lisa_Unbound_Development_History.pdf) · [Sources and test records](SOURCES.md)

![The handwritten Lisa name rotating on the Macintosh XL in the 04AU hardware recording](figures/04au-script.jpg)

*The Lisa script turning on Justin’s Macintosh XL in Test04AU.*

## What happens if we skip the desktop?

One of the first drawings for Lisa Unbound showed a torus floating above a patterned floor. On Justin Ried’s Macintosh XL, the first sign of progress was a few lines of numbers. One of the early attempts to get past those numbers sent the machine back to its boot ROM.

Justin wanted to see what the Lisa could draw if a 68000 assembly program took charge at startup. With no operating system in the way, the demo could use the accelerator directly. It would also have to find its own memory, talk to a math coprocessor, draw every pixel and even arrange for the power switch to work.

Four days later, the Lisa could turn its own handwritten name in space. When the show finished, R played it again. A second key, deliberately missing from the instructions, opened an arcade game.

The long stretch between those two screens included a working LisaDAC player and a frustrating discovery about how long it could be trusted to run beside a full-screen renderer. The surviving builds let us follow both stories.

On the pages that follow, photographs and video stills show the physical XL. The monochrome figures show concept art, test previews and individual frames captured in software.

### Follow the builds

- [The crash inside the crash handler](#0103f--the-crash-inside-the-crash-handler)
- [When FFFF meant success](#03g03m--when-ffff-meant-success)
- [A division before the curtain rose](#03n03q--a-division-before-the-curtain-rose)
- [The same turn at three speeds](#03q03s--the-same-turn-at-three-speeds)
- [A souvenir becomes the finale](#03t03w--a-souvenir-becomes-the-finale)
- [A sound card’s first quiet reply](#03x04f--a-sound-cards-first-quiet-reply)
- [The pop the checksum missed](#04g04p--the-pop-the-checksum-missed)
- [The sound stopped on a still screen](#04q04ac--the-sound-stopped-on-a-still-screen)
- [What fit inside two kilobytes](#04ad04ai--what-fit-inside-two-kilobytes)
- [The 970 frames after the music](#04aj04al--the-970-frames-after-the-music)
- [What a silent card could still tell us](#04am04ar--what-a-silent-card-could-still-tell-us)
- [Finding the right shape for the Lisa](#04as04au--finding-the-right-shape-for-the-lisa)
- [The other key on the results screen](#04av04ax--the-other-key-on-the-results-screen)
- [A pulse the Lisa remembered](#04ay04az--a-pulse-the-lisa-remembered)
- [Five scenes and one more surprise](#04az--five-scenes-and-one-more-surprise)
- [What survived the experiments](#field-notes--what-survived-the-experiments)

## 01–03F · The crash inside the crash handler

*December 13*

The original plan included a stock 5 MHz Lisa, an accelerated version and a bootable floppy. The first practical target was Justin’s modified Macintosh XL. Basic Lisa Utility (BLU) could receive a small program over the serial link from his MacBook Pro. Starting at its first byte avoided a trip through the Lisa Office System or MacWorks.

![Four concept studies of a torus, starfield, tunnel and terrain](figures/concepts.png)

*The original static studies. Orbital, Hyperspace, Vortex and After the Desktop used the proportions of a 720 × 364 Lisa. The XL would need a different composition.*

Test01 found 2 MiB of Lisa memory and a screen at $1F8000. Test02 could read the XLerator’s mapping bytes, called tags. Test03 stopped when the chosen tag came back unchanged. In 03A four tag values survived a round trip, yet 03B reached ROM error 75 and 03C restarted.

Justin discovered that the BLU disk failed its own checksum. Fresh disks passed, but the same 03C program still crashed. The next three tests isolated a normal software trap, ordinary address and bus faults, and finally one device read. In 03F that read, at $E10000, caused a bus fault. The old fault handler tried the same read on entry. It could fault while handling a fault. Recovery moved into ordinary RAM, away from the suspect device.

## 03G–03M · When FFFF meant success

*Fast memory*

The XLerator had 16 MiB installed. The documented 12 MB MacWorks configuration limit left a good question for a standalone program. How much could it reach directly, and how could it put every byte back afterward?

Test03G read the Lisa’s memory map. The address chosen for the experiment, $600000, was an invalid page in the ordinary map. In 03H every ordinary read there faulted. The next two tests separated saving the board’s 1,024 tags from the order of operations in the vendor startup code.

<a href="figures/tags.png"><img src="figures/tags.png" width="49%" alt="03J access order simulation with words 1234 and ABCD after identification"></a> <a href="figures/03m-report.png"><img src="figures/03m-report.png" width="49%" alt="03M software preview with memory block, comparison and restoration counts"></a>

*Software previews of the 03J access-order report and the 03M bank test. The 03J preview uses distinct test words. The physical machine returned FFFF in all four successful reads.*

Before the identification sequence, requested tags 00 and 40 came back as 80 and C0. After it, both selections held. Four reads returned normally. In the report, FFFFFFFF meant no measurement. **0000FFFF meant the 68000 had actually read a word.** The sequence was reproducible even though the board’s internal switching logic was still uncertain.

03K ran code and a stack inside a 16 KiB window. 03L left markers at sixteen locations per bank and checked for overlap across 128 selections. All 4,096 comparisons passed. Then 03M tested two patterns over every 128 KiB bank, one bank at a time. It checked 32 MiB of pattern data and restored 16 MiB of originals. The demo could now borrow a known region without needing to map the entire board at once.

## 03N–03Q · A division before the curtain rose

*First Light*

The 32 MHz Motorola 68882 sat beside a 16 MHz 68000. The CPU had to send commands through device registers, wait for the reply and transfer operands and answers. That conversation would eventually determine how many times a second the torus could turn.

In 03N the response register returned 0802 on all 32 reads. In 03O the board returned 42 as an integer and 42.0 and 3.375 as floating-point results. Test03P moved the working code, data and stack into fast RAM. Sixteen rounds, 112 exchanges and 48 checked results passed on the XL.

<a href="figures/math.png"><img src="figures/math.png" width="49%" alt="03P software report for peripheral arithmetic from fast memory"></a> <a href="figures/torus.png"><img src="figures/torus.png" width="49%" alt="First Light at frame 48, with dotted rear edges and a grid beneath the torus"></a>

*The 03P test report in software and a saved 03Q First Light frame. The successful arithmetic took the project from a screen full of numbers to a moving object.*

### Giving each vertex a price

03Q opened with an arithmetic check. Divide 84 by 2 and expect 42. Then a wireframe torus tilted over a perspective grid. Solid lines marked its near edges and dots suggested the far side. The CPU rotated 96 vertices around two axes. The 68882 projected each one onto the screen.

Across 256 frames that meant 24,576 vertices, 192 edges per frame and 147,459 coprocessor commands. Justin’s recording showed the torus moving and the final report holding steady. The whole sequence took roughly 44 seconds. The achievement was visible. So was the wait for each new view.

## 03Q–03S · The same turn at three speeds

*Rendering*

The fairest way to speed up First Light was to leave the torus alone. All three versions drew the same 256 views. The saved software comparisons matched frame for frame, so a faster finish could be credited to work removed from the drawing path.

<a href="figures/turn.png"><img src="figures/turn.png" width="49%" alt="03Q frame 160 with the opening of the torus facing the viewer"></a> <a href="figures/stars-grid.png"><img src="figures/stars-grid.png" width="49%" alt="First Light in the final 04AZ build above the perspective grid"></a>

*A view from 03Q and a later preserved First Light frame in 04AZ. The angles differ. The performance comparisons used corresponding frames in Q, R and S.*

| Build | What changed | FPU commands | Video estimate |
| --- | --- | --- | --- |
| 03Q | Per-vertex projection | 147,459 | About 6 fps |
| 03R | Depth table at startup | 963 | About 11 fps |
| 03S | Fast shadow buffers | 963 | About 19 fps |

03R had the 68882 calculate 320 perspective factors once. For each vertex the CPU could multiply by a stored factor and correct the small rounding remainder. It also grouped changes to shallow lines. During the animation itself the coprocessor could sit idle.

03S tackled the other slow conversation. The physical display lived in ordinary Lisa RAM. The renderer kept consecutive images in fast memory, compared them there and sent only changed 16-pixel words to the screen. In the model, display reads during animation fell from 1,850,247 bytes to zero.

The rates above come from the duration of completed sequences in Justin’s videos. The camera recorded nearly 60 frames per second. That number says how often the camera looked at the CRT.

## 03T–03W · A souvenir becomes the finale

*Four acts*

03T gave First Light three companions. Warp Drive sent 192 stars past a wandering vanishing point. Solid State shaded a twenty-faced solid with patterns of black and white pixels. Liquid Logic made waves of gray flow across the screen by combining sine functions. Each act ran 256 frames.

Justin’s Lisa poster and a lucite cube suggested something more personal. In 03U the starfield settled on a fixed center at (304, 222). The Lisa script rode one face of the spinning solid. A new fourth act replaced the plasma.

![03U views of First Light, Warp Drive, Solid State with script, and Lisa by Design](figures/four-acts.png)

*The original 03U preview. In Lisa by Design, nine shaded spheres sit in a tilted three-by-three array inside a rotating wireframe cube.*

03V optimized the four scenes. 03W cached the little drawings used to make the spheres and specialized the code that filled the script. The machine still calculated positions, depth order and sizes live. Both steps preserved all 1,024 images in software comparisons. Justin reported that Lisa by Design ran much better, and the CRT report confirmed completion and restoration of 256 KiB.

A five-megabyte ESProFile image was also prepared and tested in a model. Justin reported difficulty with Selector on the 3A ROM and screen-modified configuration. BLU remained the proven way to run the show. The disk image never acquired the same hardware confirmation.

## 03X–04F · A sound card’s first quiet reply

*LisaDAC*

The parallel card stayed in slot 2 with ESProFile on its lower connector. LisaDAC was in slot 3. Before asking the speaker to make any noise, the project had to establish which device answered there and whether its second processor would accept a job.

| Test | What happened on the XL |
| --- | --- |
| 03X | The ROM prefix at $FC8000 matched LisaDAC 1.1, with CRC A1FF1106. |
| 03Y | Six patterns and 96 checks exercised 16 bytes of shared memory. The originals were restored. |
| 03Z | A 41-byte Z80 program posted a signature, changed a counter, accepted a command and replied. |
| 04A | The Z80 sent 1,024 samples to the converter. The result was a brief, quiet tone. |

### Which edge wakes the Lisa?

04B expected an interrupt when the Z80 halted. The physical result exposed a reversed assumption. In 04C, resetting the halted Z80 produced the expected interrupt on the way out of HALT. The next goal was to get the same notification in ordinary operation.

04D reached both Z80 handler entries but the Lisa missed the expected interrupt before reset. 04E shortened the handler and synchronized two timer services before HALT. The XL captured the wake-up. 04F retained the player and added a separate service for the front power switch at the report screen. Justin confirmed shutdown worked.

<a href="figures/tone.png"><img src="figures/tone.png" width="49%" alt="04A simulated report for the first native LisaDAC tone"></a> <a href="figures/04l.png"><img src="figures/04l.png" width="49%" alt="04L software rendering of the cube with nine spheres"></a>

*Two software captures show the distance between the 04A tone test and the later 04L cube renderer. Making those activities reliable together took much longer.*

## 04G–04P · The pop the checksum missed

*Streaming*

In 04G the Lisa filled one page of sound samples while the Z80 played the other. Two starting pages and 30 refills carried 8,192 samples in 32 blocks. Justin heard two clean rising sequences. 04H switched to eight timer services per sample. The checksums agreed, the buffers held and the interrupt arrived.

Justin heard a pop at the end. The front switch stopped working properly, too. 04I softened the ending and repaired power input. Both improvements held on the XL. That listening test belonged beside the numbers.

![Photographed 04P fast RAM audio and graphics timeout on December 14](figures/04p.jpg)

*Justin’s December 14 photograph of the 04P repeat. Result 08 is the timeout. The first successful run alone would have told an incomplete story.*

04J combined sound with a moving cube and nine spheres. Three later control runs each finished seven frames with the full audio. Moving the renderer into fast RAM in 04K brought silence. A startup race could reproduce that result in software. Guarding the start in 04L brought sound back for four blocks. Reusing the older sample producer in 04M got through five.

04N followed each card word access with a read of ordinary Lisa RAM to release the card selection. It finished 32 blocks and 48 frames. Justin heard a clean ending. The more aggressive 04O stopped after seven blocks. 04P kept the conservative transfers and cached the samples. It drew 49 frames with clean audio and then stalled on a repeat run. The apparent cure had become a lead to investigate.

## 04Q–04AC · The sound stopped on a still screen

*The controls*

Full scenes in 04Q and short windows in 04R both stalled. 04S moved the audio supervisor back to ordinary RAM and stopped at block 17. The next tests removed one kind of work at a time. Repetition mattered because a single pass had already fooled the investigation.

| Test | During playback | Physical result |
| --- | --- | --- |
| 04T | Accelerator setup, no drawing | Three passes |
| 04U | Fast math via a coroutine | Stopped after 8 blocks |
| 04V | Direct call on the Lisa stack | Three passes |
| 04W | Limited display writes | Stopped at 16, then passed |
| 04X | Writes from Lisa-side code | Three cold-boot passes |
| 04Y | Small live cube | Three passes |
| 04Z | Full First Light mesh | Stopped at 29, then two passes |
| 04AA | Same mesh, no screen updates | Pass, stop at 4, pass |
| 04AB / AC | Register math, 16 / 64 iterations | Three cold boots each, all passed |

In 04AA the torus was still rotating in memory. The viewer saw a static background. The second run lost the audio anyway. That was enough to rule out a necessary role for live screen writes in this class of failure. It left the cause open.

![Photographed 04W bounded display writes report with result zero](figures/04w.jpg)

*The December 15 CRT photograph shows 04W’s successful repeat. The failed run mattered just as much.*

The longer arithmetic control in 04AC stretched the intervals between service opportunities and still passed. A more useful next question was whether the card could play the entire test without talking to the Lisa while it played.

## 04AD–04AI · What fit inside two kilobytes

*Autonomous playback*

04AD put a 633-byte player and 352 bytes of waveform, fade and score data in the LisaDAC’s 2 KiB of static RAM. The Z80 could generate the familiar 8,192 samples locally. After starting it, the 68000 did checked arithmetic in fast RAM and waited for completion. There were no refills, status reads or writes to the card during playback.

The three cold boots passed. 04AE added a small wireframe cube. It too passed three runs. The next step ought to have been straightforward. Put some of First Light back on the screen.

### An experiment we could run but could not rebuild

The 04AF binary survived a break in the archive. The corresponding source package did not. Justin ran the recovered program three times. Each report showed three complete mesh frames and the full sequence, with checksum B781. Those results were worth preserving. Continuing from the last complete source package, 04AE, kept the next build reproducible.

| Test | Drawing workload | Frames during the test |
| --- | --- | --- |
| 04AG | 24 vertices, 48 edges | 5 in each of three runs |
| 04AH | 96 vertices, 192 edges | 2 in each of three runs |
| 04AI | Same full mesh, less test work | 12 in the recorded run |

04AI cut the diagnostic arithmetic per drawing call from 64 iterations to one. It also spent less time in loops that allowed interrupts to arrive. The model had predicted 17 complete frames. Justin’s XL drew twelve and the audio finished cleanly. Against the two frames of 04AH, that was six times the work visible during the same sound sequence.

> Counting frames during an unchanged piece of audio gave us a useful comparison without pretending to know the exact refresh rate.

## 04AJ–04AL · The 970 frames after the music

*The soundtrack*

04AJ brought back the full-screen show. Justin reported that all four scenes ran and looked and sounded good. The photograph showed 256 frames for every scene. The card completed 8,192 samples, with the expected checksum B781 and 65,536 timer services. Memory, tags, card RAM and vectors came back clean.

![Software comparison report for the full-screen four-scene test](figures/04aj.png)

*04AJ’s software report for comparison. The physical report recorded 54 frames before the end of the audio phase. The nominal model recorded 24.*

The short sequence finished with **970 of 1,024 frames still to draw**. Both halves had completed their assigned work. The next experiment changed the assignment.

04AK gave each scene a looping score. The plan called for glassy notes in First Light, brass for Warp Drive, a mechanical pulse for Solid State and soft plucks for the finale. After frame 256 the Lisa asked the card to change cues. It never received the acknowledgement. To the viewer, the show froze just as Warp Drive should have started.

04AL let the synthesizer run continuously without those intermediate exchanges. All four scenes played through. Sound stopped during First Light, and the Lisa eventually timed out waiting for completion. Removing the handoff had let the pictures continue. It had also exposed a separate question about the player.

## 04AM–04AR · What a silent card could still tell us

*December 16*

A stopped player could leave its final counters at zero even after Justin had heard it play. Those fields were written only at the end. To learn where playback stopped, the next builds left small records of progress that could be read after the run.

| Test | What Justin’s machine established |
| --- | --- |
| 04AM | Memory checks, a simple tone and a finite synthesizer all passed. The synth produced 16,640 outputs and 399,360 timer services. |
| 04AN | The same synth completed beside ordinary code, fast code and fast code with display writes. All three output checksums were 195D. |
| 04AO | The full renderer returned. Sound lasted into Warp Drive. All four scenes finished, followed by a long wait for the report. |
| 04AP | Justin heard less than a second of sound. The two report pages preserved the state of an unfinished player. |
| 04AQ | Sound lasted about halfway through First Light. A replay matched the working bytes in the photo and seven of eight stack words. |
| 04AR | Sound ended early in First Light. All 1,024 frames finished. Neither watchdog recorded an expiry. |

### Where to stop

One check watched for missing timer progress while the main code continued. The other watched for continuing interrupts without sample progress. With neither signal captured, the investigators had no live program counter or electrical trace to explain the silence. The checked code and data were intact when read back. That could not exclude a transient fault.

The timeout recorded after the show could hardly explain why the music had ended in the first scene. Justin agreed to pause integrated sound here. Starting with 04AS, the program no longer touched the card, even to identify it. The short player and the failed long runs would both be useful when LisaVox XL returned to the card.

## 04AS–04AU · Finding the right shape for the Lisa

*The 68882 showcase*

With sound set aside, the question became what the viewer could see the 68882 doing. 04AS added two chapters. Continuum bent a surface of 192 vertices into a rippling, shaded mesh. Chrome traced rays into nine reflective spheres, building eight coarse views and then refining two more. The 672 reported work units described rows of work across just ten complete images.

![04AT preview of a shaded Lisa and nine reflective spheres](figures/workstation.png)

*The 04AT preview. The workstation replaced Continuum. Chrome, on the right, kept the nine-sphere arrangement from Lisa by Design.*

The workstation had a recessed screen, a drive opening, vents, a keyboard and a mouse. Justin rejected the model. The next choice was the handwritten Lisa name. Even tilted away from the viewer, its silhouette told you what machine was drawing it.

04AU reduced the curves to 219 contour points. The solid needed front and back faces, sides and the small opening inside the script. Its 876 vertices and 868 faces were too expensive to send through a long sequence of peripheral operations for every point. The 68882 supplied changing view and lighting coefficients. The CPU applied them to the geometry and filled the faces.

The 04AT workstation had passed its hardware checks. The 04AU lettering passed a harder test. Justin liked what he saw on the screen. His two report photographs showed all six chapters complete and 512 KiB restored.

In the recording, the signature took roughly 27 seconds to turn through 64 frames. Chrome took another half minute for ten views. Those two timings gave the next optimization a clear target.

## 04AV–04AX · The other key on the results screen

*The hidden game*

The 04AU film shows what made Chrome interesting and slow. Each new view has to grow across the glass before it can turn again. 04AV reduced the drawing area from 608 × 384 to 304 × 192. That cut the ray count from 102,144 to 25,536. It also shared repeated calculations in the script and took the tiny wordmark off Solid State.

![Chrome on the physical Macintosh XL with nine reflective spheres in a tilted cube](figures/04au-chrome.jpg)

*Chrome on the physical Macintosh XL, 52 seconds into Justin’s 04AU recording. The experimental chapter later disappeared from the show.*

Justin reported that 04AV ran perfectly. 04AW gave him a way to see all six scenes again. Pressing R at the results restarted the full sequence, including backup and restoration, without another serial transfer. R worked. Pressing the unadvertised G brought up **Lisa Defender** for a second or two. Then the report came back with first error 35.

At Justin’s request 04AX dropped Chrome. Five spare report fields could now preserve details of a game failure. AX also brought the three timer-byte reads together under a single fault guard. This time the recording showed three waves, the XL Core and a victory menu. Justin could play to the end, and he could feel the speed varying.

## 04AY–04AZ · A pulse the Lisa remembered

*Timing*

04AY separated boss movement from the cost of drawing its spinning shape. It added time checks during long draws and calibrated the game’s 50 Hz update clock against eight intervals between video retraces. The software tests passed. Justin ran all five scenes, pressed G and never even saw the title.

<a href="figures/04ay-Before1.jpg"><img src="figures/04ay-Before1.jpg" width="49%" alt="First results page after the physical five-scene demo in 04AY"></a> <a href="figures/04ay-After3.jpg"><img src="figures/04ay-After3.jpg" width="49%" alt="Diagnostic report showing the 04AY calibration failure after G"></a>

*04AY on the XL, before and after G. The first error changed from zero to 35. This time a second code, 0F at stage 000A, survived to identify the calibration timeout.*

The model had made the retrace bit change back on its own after a short pulse. The Lisa remembered the pulse in a latch. The hardware manual, a CPU-board schematic and the ROM’s own video check agreed on the missing step. Software had to clear the latch and arm it again. The old code was waiting for the hardware to do that job.

With the corrected behavior in the model, the unchanged AY binary observed its first event and then exhausted 65,536 polls for the opposite level. No one had to inject an error. That reproduced the failure seen in the report, though the photo could not reveal the exact internal instant at which the board stopped progressing.

04AZ reset the latch before each of nine timestamps, held it off for at least 1,024 measured timer clocks, checked the inactive level and rearmed it. The game image and all 1,088 scene canvases matched AY. Justin later confirmed the launch problem was resolved. His saved package carried this repair straight into AetherWing XL.

## 04AZ · Five scenes and one more surprise

*The finished sequence*

The final 60,160-byte transfer occupied 470 XMODEM blocks. Four familiar acts ran for 256 frames each. The Lisa script turned for another 64. The 68000 and peripheral 68882 drew the sequence on the XL. The LisaDAC stayed idle.

<a href="figures/warp-drive.png"><img src="figures/warp-drive.png" width="49%" alt="Warp Drive streaks radiating from the center in the 04AZ validation frame"></a> <a href="figures/solid-state.png"><img src="figures/solid-state.png" width="49%" alt="Shaded twenty-sided solid without the earlier script"></a>

*Warp Drive and Solid State in the final software captures. The bright facet now carries the same lighting rules as the other faces.*

<a href="figures/cube.png"><img src="figures/cube.png" width="49%" alt="The nine spheres and wireframe enclosure in Lisa by Design"></a> <a href="figures/lisa-script.png"><img src="figures/lisa-script.png" width="49%" alt="The extruded Lisa signature in the final turning sequence"></a>

*Lisa by Design and Lisa Script. The three-by-three array survived the removal of Chrome. The script that once occupied one facet now fills the display.*

<a href="figures/defender.png"><img src="figures/defender.png" width="49%" alt="Lisa Defender’s opening formation above the player and protective bunkers"></a> <a href="figures/xl-core.png"><img src="figures/xl-core.png" width="49%" alt="The wireframe XL Core in the boss test with the FPU active"></a>

*Press G after the results appear. Three waves lead to the XL Core, with the boss pose calculated live. These are 04AZ software captures.*

**R** replays the show. In the game, **A/J** move left, **D/L** move right, **Space** starts or fires, **P** pauses and **Q** returns to the report. The arcade effects use the Lisa’s built-in speaker. The five demo scenes are silent.

## Field notes · What survived the experiments

*Evidence and legacy*

The project’s most useful records were often the last things on screen. A report that stayed visible long enough to photograph let the next build start with a concrete question. Sometimes the most valuable photograph was the one taken after a successful run of a program that had failed on the previous try.

| Record | What it establishes |
| --- | --- |
| December 13 | Project notes through 03K and the follow-up test records document the corrected BLU baseline, memory experiments, restoration and peripheral arithmetic. |
| December 13–14 | First Light recordings bracket three render times. The later scene captures show what changed as the four acts took shape. |
| December 14–16 | The streaming tests, cold-boot reports and autonomous-player records distinguish a successful finite cue from the unfinished soundtrack. |
| December 16 | The 04AU film, 04AV–04AY hardware records, 04AZ release and the later AetherWing handoff establish the closing sequence and the launch repair. |

### A useful inheritance

AetherWing XL began with the memory and device routines from 04AW and later adopted the timer repair from 04AZ. Vortex XL would need a different answer to the memory question. Checking one 128 KiB bank at a time was only the beginning when the game wanted to keep a whole replay in fast RAM.

LisaVox XL would return to the distinction between generating sound locally on the card and feeding it from the host. Lisa Unbound had left both a working example and a reason to keep testing after the first clean ending.

The companion source notes identify the individual reports, photographs and software frames. All physical results here describe Justin’s modified Macintosh XL. Stock-machine performance, standalone disk boot and a sustained LisaDAC soundtrack remained separate work.

---

[Project guide](README.md) · [Illustrated history (18-page PDF)](Lisa_Unbound_Development_History.pdf) · [Sources and test records](SOURCES.md) · [Apple Lisa projects](../README.md)

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../ATTRIBUTION.md)
