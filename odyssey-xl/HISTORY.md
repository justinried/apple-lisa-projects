# Odyssey XL · The ship kept flying

[Illustrated history](Odyssey_XL_Development_History.pdf) · [Build index and controls](README.md) · [Hardware reports and sources](SOURCES.md)

*Macintosh XL · December 2026 · Development history*

![The fighter crossing the wisps of the Veil](figures/sky1.png)

*The Veil, the first sky in Odyssey XL 1.0. This is a frame from the Final software test. The blue and gray CRT photographs below show Justin Ried’s Macintosh XL.*

## The sound of a successful failure

Justin played the same 80 seconds of music three times. He was trying to catch the moment the music stopped. He knew where to point the camera and roughly when it would happen. We had programmed the sound card to stop about 17 seconds into the flight.

By then he had heard *Night Flight* hundreds of times. He could hear the hitch. He described it as a relatively minor interruption. The music came back. The starship was still on its way.

The fourth flight forced three interruptions. Then Justin tried a fifth flight with no scheduled stops. In that one, the LisaDAC stalled all by itself. That was the result we had been waiting for.

Early in development, the sight of a ship still flying after the sound stopped meant the experiment had failed. By the end, keeping the ship flying through that same event was part of the design.

## P01 to P03 · A pilot who needs no help

Justin wanted something he could start on his Macintosh XL and leave running. No lives, no high score, no last level. A pilot should be able to take the ship out, get into a little trouble and bring it through without anyone touching the keyboard. There was one temptation. If you happened to walk past, you ought to be able to reach down and tap Space.

P01 was silent. The fighter banked around rocks, turned over and showed its darker underside as the canopy disappeared. The pilot varied the flight using the timing of the launch. A roll request could wait for an approaching rock to clear.

![Small approaching rocks in the dense central stream of the silent P01 preview](figures/p01.png)

*P01 software preview, about four seconds in. Look just above the ship’s nose.*

There was already too much going on straight ahead. P02 cut the number of paths crossing the middle from 272 to 165. Another 75 came into view farther out. The edges still gave a good impression of speed. The center left room to see an interceptor approach.

The two ships needed different voices. The enemy’s shot rose in pitch. The fighter answered with a descending pair of cannons. P02 added hyperspace, too. In P03 a passing rock swelled in volume and dropped in pitch as it swept by. The Lisa’s built-in speaker played one voice at a time. Leaving space between sounds made it easy to tell who had fired.

## P04 and P05 · Someone to fly with

In *New Horizons*, a turn gave the viewer three measures of distance. The far lights barely moved, the planet shifted a little and the moon traveled farther. A comet sometimes crossed the view without the pilot doing anything about it. It was one of the first things in Odyssey that you could simply watch go by.

P04 shuffled eight kinds of sky. An early jump brought a ringed giant into view. P05 gave the pilot company. Two escorts drew alongside, followed the leader through a roll, broke away and met up again after a jump. A high camera made it possible to see the shape of the formation.

![The three ships seen from behind and above near a banded planet](figures/p05.png)

*The P05 camera study. The same flight looks quite different once the camera leaves its position behind the leader.*

One test of Space produced an asteroid encounter when Justin expected a roll. Another flight seemed to stay in fast motion after a jump. The speed change proved difficult to reproduce. P05A added a clock monitor and a record of the first correction so that the next report could say more than “it felt fast.”

Justin remembered SoundCap playing short clips through his LisaDAC under Mac OS. That left him with a question. Could the Macintosh XL play a real score for the entire voyage?

## P06 · A frame was too long to wait

The [LisaVox XL experiments](lisavox-xl/HISTORY.md) had taken a melody from the built-in speaker to an eight-bit player running on the LisaDAC’s Z80. *Overtones* gave Odyssey a known sequence of samples, including quiet intervals and test tones. Classic flight worked. The card could finish a test with the picture still. Run them together and sometimes the music stopped while the ship carried on.

The two processors had radically different ideas of a short wait. At six pictures a second the 68000 could take about 167 milliseconds to finish a picture. At roughly 11,370 samples per second the Z80 went through a 256-byte page in **22.5 milliseconds**. More than seven pages could go by in the time it took to draw one frame.

The card alternated between two pages. Each time the Z80 finished one, it cleared a byte to release it. The host filled the free page, checked ownership, wrote a sequence number and read it back. The 68000 needed places to do this work *inside* the picture. Restoring up to 96 spans of old background at a time gave it natural opportunities to check the clock.

P06D26 dropped an expensive readback of each individual sample. The page checks and final checksum stayed. P06D27 halved the moving paths, held the planet still and moved the moon less often. The same 80-second test on the XL went from 302 to 478 frames. Both tests gave the sound card the same job.

The [six-frame flight note](Odyssey_XL_LisaDAC.md) preserves the exact counts and the cost of giving up byte-by-byte diagnosis. D28 brought back an autonomous route. D29 gave the wingmen one slow pullback and left out fights and rolls. D30 replaced the diagnostic program of music and tones with an uninterrupted performance of *Night Flight*. D31 let Justin turn it down with J and back up with K.

The ship also had to move faster. An outline shifted one pixel sideways might straddle a different pair of screen words. D31 saved the alignments for five common poses in advance. By D33 the XL managed 21.3 fps overall, though formation still ran at 15.1. D34 stored the escorts facing both ways at all 16 horizontal bit positions. It also saved the four positions each comet shape could actually use.

## P07A to P07M · What a short run missed

P07A put two Lisa memory layouts in one BLU download. For the soundtrack, Profile E paired 2 MB of Lisa RAM with 16 MB of fast RAM, the 68882 and a LisaDAC in slot 3. With the route held steady, Justin could run one version, return to the menu and try the next on the same machine.

A small experiment in P07F paid off. The renderer could leave 24 distant stars in the saved background. They came back whenever it restored a patch of sky. In two runs apiece, the comparison versions showed 23.5 fps and the cached version showed 24.6. P07G kept the cache. In the next round, some attempts to reduce screen writes actually slowed the model down. Checking whether a word had changed could take longer than writing it.

Now the song had to end without the music stopping. P07K joined two plays. P07L joined four. Justin reported that all three transitions in the four-play test sounded seamless. P07M tried ten plays with no return to the menu.

About 686 seconds into one run, the host was still waiting for a free page. The next publication would have been hexadecimal `7703`. On a fresh attempt the flight went right through it, across all nine joins and through a timer rollover. An 80-second pass could look perfect more than eight times over before this fault appeared.

## P07N to P07X · Ask the card a question

P07N put the ten-play test beside a version with the screen held still. Further tests caught different kinds of stops. The Z80 could report a missed deadline. It could also leave its status at “running” while the same page remained busy.

P07R allowed an isolated one-tick miss and kept the next deadline. On the XL, two adjacent samples missed in succession. P07S shifted the following targets by the accepted tick, giving the next sample its usual time. A later stop still left the card reporting `A1/00`. A late sample and a motionless player needed different tests.

P07T through P07W watched the foreground loop and timer, tried a tone entirely in card memory and varied what the host wrote. In one comparison the host returned only the ownership tag. In another it sent the usual burst to scratch memory. In a third it wrote into the actual playback buffer. A steady tone let us change the traffic while keeping the sound familiar.

![P07X T on the Macintosh XL with the execution report and five matching observations](figures/p07x-t.jpg)

*Justin’s P07X T run stopped during the fifth pass. The line beginning WAIT reports FG N, IRQ N and BUS Y.*

P07X asked the running program to replace two markers. After about 444 seconds of music, neither the foreground loop nor the timer interrupt renewed its marker. The host could still write and read back patterns at a scratch address. That proved access to those bytes. It could not tell us why the player had stopped.

The [lower-polling test](figures/p07x-p.jpg) finished all 35,540 pages. It had also started on a fresh boot, while T followed another flight. With an intermittent fault and different starting conditions, a single success could hardly settle the matter. Justin had a better use for the next session. If the ship still flew, could it pick up the music again?

## P07Y and P07Z · The seventh restart

P07Y made the fault easy to rehearse. Test 2 muted the card and deliberately stopped the Z80’s progress once. Test 4 did it three times. Justin’s three runs of 2 and one of 4 accounted for six scheduled stops. All six recovered.

Then came the unscripted run. The [P07Y photograph](figures/p07y-p.jpg) shows `FORCED 0000`, `OTHER 0001`, `TRY 0001` and `OK 0001`. At page `2A59` the host had lost progress for real. The new player started from `2A56`. The flight finished ten passes, with the two checksum fields agreeing at `EACB` for the last segment.

The difference of three pages tells part of the story. The host backed up to the last trustworthy pair of buffers, aligned on an even page. That could repeat a little music. Jumping forward risked losing music the listener had yet to hear. After checking and restoring the card, the host rebuilt the player, brought the level up in eight steps and required two successful refills before counting the recovery.

P07Z moved three observations into the half-second wait while the ship could still fly. If progress returned, the host discarded them. Otherwise it took the final readings, checked for movement and proceeded only if the evidence allowed a restart. This saved time without shortening the half-second threshold.

| XL test | Restart command | Two refills later | Gap between frames |
| --- | ---: | ---: | ---: |
| [2 · first](figures/p07z-2.jpg) | 726 ms | +58 ms | 241 ms |
| [4 · first](figures/p07z-4.jpg) | 722 ms | +59 ms | 241 ms |
| 4 · second | 717 ms | +61 ms | 260 ms |
| 4 · third | 723 ms | +60 ms | 241 ms |

The command went out within 800 ms in every trial. The timer measured the command, so the audible gap could differ. Justin heard a shorter hitch. Three frame gaps came in under the 250 ms goal. One missed by 10 ms.

## P08 · Stop when you want to

P08 took out the deliberate stops and let the song repeat until Justin pressed Q. A planned 15-minute test lasted **22 minutes and 48 seconds**. The pilot made 17 jumps. Seventeen comets passed. *Night Flight* played through 17 complete loops. There was one stall and one verified restart.

![The P08 hardware report with 1,368 seconds, 17 loops and one successful restart](figures/p08.jpg)

*P08 on the XL. The restart command came 716 ms after the last handoff. The gap between displayed frames was 242 ms.*

Ending a continuous stream turned out to be a counting problem. At the instant of a stop, the host could already have written samples that nobody had heard. The card acknowledged the request halfway through a page. Odyssey removed the queued tail from its calculation before comparing the two sums.

The photograph shows 60,742 pages published and 60,741 whole pages played. Multiply 60,741 by 256 and add the last 128 samples. The result is exactly **15,549,824**, the number on the screen. The one-page difference is what a clean stop can look like.

There were limits. After a restart the checksum covers the new segment. Odyssey permits four restart attempts per flight. If it exhausts them and can clean up safely, it can continue in silence and report an audio failure. An unsafe cleanup ends the session. We still do not know what triggered the original stalls. We had enough evidence to start working on the sky again.

## P09 and P10 · Let the rocks have the screen

The moving points had begun to look like snow. A planet hung almost motionless in the distance while bright particles flew by at every imaginable angle. Justin wanted fewer near particles on related trajectories. If the sky was going to get busy, he had something much bigger in mind.

![Tumbling asteroids pass the fighter beneath Diamond Dust](figures/belt.png)

*The belt in the Final model. One large rock has nearly left the screen at the left. The next is coming in from the right.*

The old pair of passing rocks became a field with nine main passes, seven shards and 64 small fragments. Slow rotation was enough. Light could catch a new face as a rock approached. We lit three irregular meshes from one direction and saved 34 views of them, 14 each for two shapes and six for the third. The build packed the drawings and their masks into 29,716 bytes. The 68882 helped prepare a trigonometric table before flight. During the pass the 68000 chose a view by age and depth.

Justin suggested letting the soundtrack fade away as the belt approached. Turning down the level by itself would leave the processor doing the same work. The saving came once both playback pages contained silence. The host could leave all 256 sample bytes in place, advance the song and return the page with a new tag. Ownership checks and the stall watch continued. At the far side the music came back farther along, as though the radio had been playing the whole time.

P09 showed **24.2 fps** at the end of the flight. The close passes still looked slow. Its 529 belt frames across two passages of about 18.3 seconds put the crossing near **14.5 fps**. P10 gave the belt its own counter. It read **17.5 fps** on the XL.

P10 clipped each interior row once, shifted neighboring words in pairs and recorded the area they covered together. The pictures of the rocks stayed the same. For a more careful comparison, the model found 151 instants in the first crossing when both builds displayed a frame. Every pair matched, byte for byte. The XL photographs show the speed. The matched frames tell us what we kept.

![An interceptor exchanges fire with the fighter near the sun](figures/duel.png)

*Interception in the Final model. The XL’s speaker takes over for the exchange of fire.*

A longer fade gave the viewer warning. Once the card’s queued pages were quiet the built-in speaker could sound a scanner call and the first enemy shot. Timer 1 kept the flight moving. The speaker used Timer 2 and the shift register when they were free. In the [P10 hardware flight](figures/p10.jpg), the speaker started 29 effects across a voyage that included two duels.

## P11 and P12 · A reason to linger

Justin liked *Interception*. He wanted time between the interesting bits to enjoy the music. *Open Skies* gave the opening world about 45 seconds of uninterrupted music. The first jump led to an eclipse. At its narrowest the ring of light held for just over three seconds.

P12 gave the other planets small things to do. A glint caught a crater rim. Lights traced a broken line across the night side. A loop rose from the sun. When the shadow passed, a single point of light returned at the edge. These details worked because you could miss one.

The build stored 151 small masks for eleven sequences in 5,664 bytes. It added at most one effect to a world at a time during cruise. The next picture restored the affected area from the saved background. A new planet-sized drawing for each glint would have cost far more.

The [P11](figures/p11.jpg) and [P12](figures/p12.jpg) flights both recorded 18.4 fps in the belt. They spent 80% and 85% of refill pages at full music level. Full music meant the listener’s chosen level, usually 80% volume. A long, quiet stretch of sky had become something the log could measure.

## P13 and P14 · The first boot from disk

For much of development, trying the next build meant starting BLU and sending a program over a serial cable from a MacBook. For *Deep Space Radio*, Justin wrote a CompactFlash card with XProFile Utility, put it in the Macintosh XL and selected the internal drive. Odyssey booted directly.

The reader came from [Vortex XL](../vortex-xl/HISTORY.md). At handoff it checked the memory map and screen position, moved itself out of the way and read the packed program. A checksum stood between the last read and the jump into that program. There was no operating system waiting underneath the flight.

Disk space had opened up. Space in ordinary Lisa RAM was still tight. P13 made 16 recorded phrases do considerably more than 16 phrases’ worth of work. A list of 42 choices determined what played next. Two arrangements could share the same bank. The music ran for about 210 seconds, with no disk reads in flight.

There was a small correction to the sky, too. After the snowstorm had cleared, almost nothing seemed to come from ahead of the ship. P13 let six of the 24 near particles appear earlier on their existing paths. Two first appeared just 11 pixels left and eight pixels right of center. The ship now flew *into* the field again.

Then came the listening test. In *Afterglow*, Justin had trouble finding the opening tune among the chords. P14 replaced it with *First Light*. Its melody had about 40 seconds to establish itself. The four pieces kept the same running time. The pilot shortened individual scene intervals by roughly 10–20%, including a reduction from 900 ticks to 810 in the belt.

The P14 photographs also put the clean runs in perspective. The [shorter flight](figures/p14-short.jpg) needed three restarts in 6:28. The [longer one](figures/p14-long.jpg) needed one in 17:31. All four succeeded. An average from either run would have been a poor prediction for the next one.

## P15 · Three waits and a handful of stars

Justin photographed the startup sequence one screen at a time. That divided a long wait into three quite different jobs.

| On the Macintosh XL | P14 | P15 |
| --- | ---: | ---: |
| Apple-1 to Odyssey’s first screen | ~40 s | ~29 s |
| First screen to the menu | ~28 s | ~2 s |
| P to the first moving frame | ~36 s | ~8 s |
| **Total, excluding time at the menu** | **~104 s** | **~39 s** |

[The old checklist](figures/p14-setup.jpg) gave no indication of which step was taking time. P15 left the unused small-memory version off the disk. Two [lines under the hourglass](figures/p15-boot.jpg) showed the program arriving and the audio expanding. A faster decoder shortened the wait at the illustrated title. The biggest saving after P came from having the eight planet maps ready. Their 32,768 bytes packed down to 6,252. The machine could unpack the worlds it used to draw from scratch.

| [P14 · stars in the shadow](figures/p14-eclipse.jpg) | [P15 · a dark silhouette](figures/p15-eclipse.jpg) |
| --- | --- |
| ![Light points inside the black disc on the P14 CRT](figures/p14-eclipse.jpg) | ![The P15 eclipse on the CRT with a dark interior](figures/p15-eclipse.jpg) |

*Justin’s photographs show different moments in the eclipse. Look just inside the outline of the dark disc.*

The crescent was convincing until you saw stars shining through the planet. P15 masked the disc after drawing the sky and lights, before drawing the fighter. Sixteen alignments of a 37-pixel-radius circle let the code start at any bit in a screen word. The saved sky still held the stars. They came back when the shadow moved on.

## P16 · Bringing Night Flight home

For a while, Justin wanted to hear almost anything other than *Night Flight*. When it was finally gone, he missed it. The solution was to give it the last 80 seconds of a much longer program.

*Midnight Radio* opens with *First Light*, then plays *Low Orbit*, *Dawn Arc*, *The Long Way Home* and the complete *Night Flight*. The second arrangement swaps *Low Orbit* and *Dawn Arc* and varies the phrasing. The pilot defers encounters to leave the last song room to play.

The two stored masters occupy 1,819,648 bytes in Lisa RAM. One trip through the arrangement yields 3,296,768 samples, almost four minutes and 50 seconds. At that point the other arrangement can begin without stopping the player. The machine never has to fetch the next track from the disk.

Space came back. In clear cruise a tap gives the ship about 1.8 seconds to roll. A press too close to a maneuver is ignored. Early Odyssey could save the request for later. By P16 the relationship between the radio and the route was worth keeping, and a surprise roll several seconds after the keypress made less sense.

## P17 · Eight skies in three legs

Every object had to work at 608 × 431 in one bit. How much of the screen could an object occupy before the fighter got lost in it? The Veil, Far Harbor and The Still Point kept their wide compositions. The other five studies worked better at a smaller scale.

| First survey, in flight order | Next stop |
| --- | --- |
| ![The Veil, an emission nebula](figures/sky1.png) **01 · The Veil** | ![Diamond Dust, a dense star cluster](figures/sky4.png) **04 · Diamond Dust** |
| ![Twin Dawn, a binary system](figures/sky5.png) **05 · Twin Dawn** | ![Far Harbor, a spiral galaxy](figures/sky2.png) **02 · Far Harbor** |
| ![The Still Point and its bright disc](figures/sky7.png) **07 · The Still Point** | ![The Iris, a planetary nebula](figures/sky3.png) **03 · The Iris** |
| ![Fault Line, a fractured moon](figures/sky6.png) **06 · Fault Line** | ![Lighthouse, a pulsar with two jets](figures/sky8.png) **08 · Lighthouse** |

*Final software captures. The numbers are the positions on the flight card. The eclipse still takes place between Twin Dawn and Far Harbor.*

The pilot reaches Twin Dawn at about 1:07. After the first jump, totality comes at 2:42. The spiral arms of Far Harbor appear during *Night Flight*. The last stop, Lighthouse, comes into view at about 6:05.

The program stored the eight skies as horizontal runs of picture data. It interleaved them in 16 groups so that a sky could gradually emerge. The packed atlas occupies **30,568 bytes**. One full 608 × 431 bitmap takes **32,756 bytes**.

Justin’s [416-second flight](figures/p17.jpg) lit all eight positions on the report. He also rolled five times. Once the first survey is over the pilot alternates familiar planetary systems with visits drawn from a shuffled set of deep skies.

## P18 and P19 · Where did the suns go?

The original wingmen had been good company. Justin wanted them alongside again when he rolled, and he wanted the side pass back. In P18 the leader could start a formation roll with Space. Each escort followed 25 pilot ticks after the ship ahead. If the visitor left the keyboard alone, the pilot could lead the roll anyway.

The sequence of three views revealed a mistake. The ships swung around beautifully. The two suns stayed pinned in exactly the same place on the glass.

| Line abreast | High three-quarter |
| --- | --- |
| ![Three ships abreast under Twin Dawn](figures/line.png) | ![The formation seen from above with no suns](figures/high.png) |
| **Side pass** | **Return to cruise** |
| ![Two ships crossing the side camera](figures/side.png) | ![Twin Dawn returns behind the three ships](figures/cruise.png) |

*Four frames from the Final model, in order. The background now follows the direction of the camera.*

P19 temporarily removed the visible bands of the destination from both the background and the working picture. The normal camera restored exactly as much sky as had been visible before the cut. The same rule worked for a moon or a planet. It took no extra scene.

P18 had also restored J and K. With a working volume control, a choice of when to roll and an automatic pilot, there was very little left to ask of a visitor. Except perhaps to let us say goodbye.

![The illustrated flight card with all eight destinations marked](figures/home1.png)

*Homebound’s flight card as it appears after the Final model’s 6:48 flight.*

The ending used to be a page of hexadecimal numbers. The flight card now remembers where you went. Leave early and it can say “The stars will be here when you return.” Stay for the whole survey and it names the first and last skies. D still brings up the diagnostic report. If the shutdown checks fail, the report comes up on its own.

## Release candidates · The last line

RC1 kept the corrected *Homebound* credits and flight behavior. As Justin watched it run he wondered how someone walking up to the machine would know what the keys did.

RC2 put a single line of controls eight pixels above the bottom edge. It clears for the belt, camera cuts, hyperspace, totality and combat. Changing the volume briefly uses the same space. H hides both displays. The keys still work. The choice survives a trip back to the Flight Deck.

On the [physical XL](figures/rc2.jpg), Justin confirmed the hints and H toggle. He stopped after 5:49, with the volume at 70%, five requested rolls, one wing roll and all three camera views recorded. Seven of the eight skies had appeared. There were no dropped ticks, stalls, underruns or late refills. Both checksum fields read `2ED3`.

That empty eighth position is worth keeping in the record. The [Final software flight](figures/run1.png) ran for 6:48 and saw all eight. They were different flights. To check the release itself we compared Final with RC2 under identical scripted conditions. All 12,264 displayed flight frames and 4,640,384 samples matched, including their timing. The expanded program changed in just three version labels and its integrity word.

On the first flight, Space was a small invitation to join in. On the last, you could reach down, roll the whole formation and put your hands back in your pockets. The pilot would take you the rest of the way.

*Thank you for joining the odyssey.*

---

Justin Ried conceived and directed Odyssey XL, chose the music and artwork, tested builds on his Macintosh XL and photographed the screen. OpenAI’s ChatGPT helped with programming, original artwork and music, test tools, analysis and documentation. Thanks to James MacPhail of **Sigma Seven Systems Ltd.** for creating the XLerator and to the **LisaList2.com** community.

[Hardware reports and source notes](SOURCES.md) · [LisaVox XL](lisavox-xl/HISTORY.md) · [Apple Lisa Projects](../README.md)

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../ATTRIBUTION.md)
