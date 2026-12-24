# Vortex XL · From the first shot to Totality

[Illustrated PDF](Vortex_XL_Development_History.pdf) · [Build index](README.md) · [Hardware results and sources](SOURCES.md)

*Macintosh XL · December 20–21, 2026 · Development history*

## The last shield

In the last fight of P07A, Justin Ried had one shield left. The Orrery had one hit left. You could tell by reading the numbers at the top of the screen. It was much harder to tell by looking at the enormous machine spinning in the middle of it.

Moments later, the entire field collapsed into a thin line of light. Even in a small playback window, that moment was unmistakable. It suggested a way to show the player how close the fight was to ending. What if every hit took a bite out of the sun?

That was the idea behind **Totality**, the last build of Vortex XL. At the beginning of the evening we were still working out how to make the first shot land.

### A vector game on a one-bit screen

Justin’s first question was whether his Macintosh XL could run arcade games through MAME. Two favorites were *Tempest* and *Star Wars*, with their bright vector displays. He wanted that sense of motion on a monochrome CRT, with a mouse, a keyboard and the Lisa’s own speaker. We built an original tunnel shooter in 68000 assembly. The Download Code command in BLU 0.9 loaded the program directly into memory. The game ran without an operating system or arcade ROM.

Justin chose the direction of the game and tested the successive builds on the XL. ChatGPT developed the code and the host-side tests with him. A scripted pilot made it possible to repeat a difficult scene. Only Justin could tell us how it felt to steer through it on the real display.

## P01 · One shot worth 100 points

*First playable*

The first target appeared directly above the ship. Hold the fire button and the score should change from zero to 100. Then move the mouse to line up the next shot. In a few seconds we could check input, aiming, collision detection, scoring and the sound of a hit.

![Halo’s round tunnel and Rift’s spiral, both divided into sixteen firing lanes](figures/p01-courses.png)

*P01 model stills. Halo and Rift share the same sixteen lanes.*

### Sixteen lanes made the illusion work

Move the mouse horizontally to steer around the rim, or tap A and D to step one lane at a time. Hold the button or Space to fire. The game looked three-dimensional, but a shot needed only a lane number and a depth. The dots ahead of the ship, the drones and the shots followed the same path. A shot struck the nearest drone it crossed. A winged drone needed one hit. A diamond shed its armor on the first hit and revealed the wing underneath.

The player defended the entire rim. A breach anywhere cost one of five shields. Halo sent 18 drones, Nova 24 and Rift 30. Each kill earned 100 points, for a perfect score of 7,200. Once per sector, **C** could clear every visible drone. Pressing it on an empty field saved the charge.

The launcher inherited its keyboard and mouse interface, timer calibration and memory safeguards from *Lisa Unbound* and *AetherWing XL*. Inside a 512 KiB window of accelerator memory, the game kept the background, a working image and a copy of the last screen. Comparing them in fast memory let the 68000 write only the changes to the Lisa display.

Justin reported that the first build played perfectly and sounded great. He also wanted the first level slowed down by a quarter to a half.

## P02 · Slow the drones, keep the controls quick

*Flight notes*

We could have slowed the entire game. That would also have made the ship slower to steer and delayed the next shot. We changed how far each drone advanced on a tick and let it carry the unused fraction into the next tick.

| Sector | Speed relative to P01 | Reserve spacing | First breach if idle |
| --- | --- | --- | --- |
| Halo | 62.5% | 1.12 s | 3.84 s |
| Nova | 87.5% | 0.80 s | 2.76 s |
| Rift | 100% | 0.56 s | 2.40 s |

The 37.5% reduction in Halo fell in the middle of Justin’s requested range. The table gives design timings at 50 simulation ticks per second. Steering, fire rate and sound kept their original timing.

### Put the pulse under the middle finger

Justin moved the pulse from **C** to **S**, between **A** and **D**. We mirrored those controls on **J/K/L**. The input handler combined keys that meant the same thing. Hold J, press A, then release J and the ship still turns left. Either hand could steer while the other held Space or worked the mouse.

Three moving layers of stars gave the tunnel depth. Two lights circled the rim while the pulse was available. Spend it and the lights went out as the stars accelerated. The player could check the charge without looking away from the ship.

![A single shooter against starfields in Nova and Rift](figures/p02-starfield.png)

*P02 model stills. The ship follows the rim in Nova and Rift. The inner dots mark the firing lane.*

P02 played perfectly on Justin’s XL. His next request was to make the tunnel itself move.

## P03 and P03B · How much motion could the XL afford?

*Graphics tests*

We kept the launch rim steady and let the interior twist. Eight poses per course took just 2,304 bytes for all three tunnels. The 68000 filled in the positions between them. Shots, drones and aiming lights all followed the changing lane centers, so a shot that looked right could still land.

P03 gave each explosion 16 sparks. Shots faded over 120 milliseconds. The ship left a longer trail. Justin reported smooth play, and P03B doubled the sparks, added a ringed planet and a crescent, and put eight moving lights into the scene. An opening pulse could now put 128 sparks on screen at once.

![The P03 spiral next to a P03B field with a ringed planet, lights and sparks](figures/p03-comparison.png)

*Model stills from P03 and P03B. The rim stays readable while the center turns and the sky fills in.*

### A deliberately bad experiment

We ran twelve versions of the same mouse-and-pulse test in the host model. One version copied every byte of the composed screen. Another combined that full copy with extra drawing until the test failed.

| Selected model run | Mean fps | Dropped ticks |
| --- | --- | --- |
| P03 baseline | 29.0 | 0 |
| P03B comparison build | 27.0 | 0 |
| Copy the entire screen | 11.1 | 0 |
| Full copy plus extra effects, up to failure | 10.4 | 4 |

The 11.1 fps result was the warning. The 68000 could advance the game by several ticks before showing another picture. The game clock could keep up while the player saw too few images to steer comfortably. Justin found P03B played perfectly on the XL. We kept the richer effects and the selective screen updates.

## P04 and P04C · The ghost was in the drawing code

*Hyperspace*

P04 flew the ship into hyperspace between sectors. After Rift, five outlines curled around a black disk. Jets emerged at the poles, a flare crossed the center and the playfield shrank to a single lit pixel at **(304, 218)**. The last point held there through the end of the sequence.

The journeys used memory normally occupied by shot paths. There was no need to track a projectile while the player was between sectors. Packing the larger program also let us send a 63,104-byte image, 1,536 bytes smaller than P03B.

Justin liked the jumps and the singularity. He also saw ghost images when he swept the shooter around the rim.

![The P04 hull leaves dotted outlines behind it. The P04C hull at the same position has a clean edge.](figures/p04-shooter.png)

*P04 on the left and P04C on the right. The same scripted turn exposes the dotted copies behind the ship. This comparison contains no simulated CRT afterglow.*

### What should linger?

In P03 we had deliberately imitated the fading glow of a vector display. The renderer remembered four previous ship positions and drew increasingly sparse copies for 12 ticks, almost a quarter of a second. On a fast reversal, that was long enough to leave several plausible locations for the player.

P04C removed just those old hulls. The projectiles, explosions and shockwaves kept their trails. The comparison used 85 matched image pairs. Justin then made the decisive check on the physical CRT. The ghosting was gone.

A trail behind a projectile tells you where it came from. A trail behind the player can make it harder to tell where you are. The clean ship stayed for the rest of the project.

## P05 · The Warden shoots back

*Event Horizon*

At the end of Rift, the moving web stopped in its last pose. Four turrets opened over it. The player who had spent three sectors trying to stay lined up with a target now had to leave the lane just as a shot was about to connect.

![The Warden’s four armored targets and its exposed reactor](figures/p05-warden.png)

*P05 model stills. Four armored targets give way to two firing lanes that reach a single reactor.*

A flashing marker and a warning tone announced an incoming bolt. Once it locked, stepping one lane away was enough. Three hits broke each turret. The two openings into the reactor moved together, three lanes at a time. Either opening counted against the same eight hits.

The **LEFT** display changed jobs. During the waves it counted drones. The Warden started it at 20, the sum of twelve turret hits and eight reactor hits. The Warden arrived with a fresh pulse charge. It could cancel the incoming bolt and hit every surviving turret once. The perfect score rose to 9,900.

### More memory, less work during a fight

P05 expanded the fast-memory window to 1,792 KiB. A full MiB went to 256 tunnel poses and their paths. At the Warden’s entrance the renderer saved the clean web as the background, leaving the moving machinery to be drawn over it. In a fixed-input model comparison, the optimized version matched all 2,032 screens from the more expensive redraw.

The speaker driver used Timer 2 and the shift register in the Lisa’s VIA interface chip. With one voice to work with, it fitted a bass beat into gaps between higher-priority effects and shortened the interval as danger approached. Justin liked how the Warden looked and reported that P05 played perfectly.

Before P05, he had asked us to use as much of the XLerator’s 16 MiB as we could. Why were we still using less than two?

## P06 Memory Lab and P06D1 · Sixteen megabytes and nowhere to put them

The XLerator had 128 banks of fast RAM, each 128 KiB. Earlier *Lisa Unbound* tests had already reached all of them, one bank at a time. Vortex XL needed to borrow many banks at once and put back what had been in them when the player quit.

P05 saved a copy of its fourteen banks in ordinary Lisa RAM. The Lisa had only 2 MiB there, and the program and display needed some of it. At the higher tested load address just 51,764 bytes remained below the screen. A fifteenth 131,072-byte bank would run straight into it.

### A promising idea fails on the first photograph

The Memory Lab asked whether a 16 KiB page might contain the same 128 bytes repeated all the way through. We could save that short pattern once. A synthetic test worked, and a change to the very last byte correctly disqualified a page.

The P06D1 survey read the real machine’s fast RAM after a cold boot without writing test patterns into it. **Zero of 1,024 pages** passed the exact repetition test.

![P06D1 shows zero exact pages out of 1,024 and a repacking estimate of 16,384 KiB](figures/p06d1-survey.jpg)

*Justin’s P06D1 photograph. Every dash in the grid means no exact repeat. The lower right still says REPACK ALL 16384.*

The survey also priced a more flexible approach. Keep the data raw, record changes from the previous four-byte word, or record exceptions to a 128-byte pattern. Choose the smallest representation separately for each page.

Keeping the original fourteen banks uncompressed left room for an estimated 7,424 KiB in order, or 10,624 KiB by picking cheaper banks. Repacking the first fourteen as well brought the estimate to **16,384 KiB**. We had a prediction. We still had to prove we could give the memory back.

## P06D2 · Giving every byte back

*Full bank test*

P06D2 was a separate diagnostic. First it packed a copy of the accelerator’s contents into ordinary memory. It then reconstructed each page and compared it with the original through two different views of the hardware. Only after both comparisons succeeded could the program write test patterns.

The proposed game layout kept 6 MiB at fixed addresses. The other 10 MiB came into view through one 128 KiB window, one bank at a time. The board’s mapping tags determined which memory appeared there. The diagnostic wrote a pattern, checked it, repeated the exercise with its inverse, put the original contents back and read them again.

![P06D2 shows all 128 banks tested and all 16,777,216 original bytes matched](figures/p06d2-restore.jpg)

*Justin’s P06D2 photograph. Both patterns verified. The final audit matched 16,777,216 original bytes.*

| What the XL reported | Result |
| --- | --- |
| Banks checked | 128 of 128 |
| Backup space used | 207,132 of 1,875,968 bytes |
| Mapping tags restored | 1,024 of 1,024 |
| Original bytes that matched | 16,777,216 of 16,777,216 |

Justin also wanted to finish a test at the front of the computer. Once restoration was complete, the report invited him to use the front power switch. He confirmed that it worked.

The small backup was a property of that particular boot. The game checked again at every launch against its own smaller limit of 1,835,008 bytes. A backup that would not fit selected the fourteen-bank version. A failed mapping check stopped startup. Interrupting restoration could still leave memory changed.

## P06 · The machine remembers your last shots

*Binary Eclipse*

The first thing the player saw was a pair of suns. In Halo and Rift, two wells now flexed independently under one continuous rim. Two of the sixteen firing lanes crossed the bridges. The dots ahead of the ship had to tell the truth even when the path curved into the other well.

![The paired wells of Halo and Leviathan over the bridges in Rift](figures/p06-binary-eclipse.png)

*P06 model stills. The linked wells in Halo and Leviathan over Rift.*

The Warden moved forward to the end of Nova. Rift gained **Leviathan**, a horned head followed by ten articulated vertebrae, four armored plates and a moving jaw. With its core exposed it could threaten two opposite lanes at once. The player had to watch both sides of the screen.

### Was the pause a performance problem?

Justin noticed a change of pace after the Warden and again after Leviathan. Both times the machine was showing him his own last shots in slow motion.

The full-memory version held 72 completed screens in a circular buffer. During the final exchange the recorder could save a screen every three ticks. Playback advanced every five. The game displayed those images without awarding points again, replaying inputs or firing the sound effects a second time. A fresh click or press of Space skipped the replay.

Two hyperspace flights occupied 384 more slots. Those scenes were prepared at startup. The last collapse still began with the particular shape of Rift the player had just fought in.

Justin’s report showed **12,300 of 12,600 points**, two shields remaining and no discarded simulation ticks. The two slowdowns had occurred exactly where the replays belonged.

![P06 photographs showing a score of 300C in hexadecimal and the restored memory report](figures/p06-reports.jpg)

*The P06 photographs. The game report and the memory audit alternated on the same screen.*

## P07 Sector Lab and P07 · A moment to breathe before Umbra

*Event Horizon*

Justin wanted a short pause to announce each new sector. The Sector Lab tried it first with Nova and Rift. Two lights moved toward each other for 100 ticks while the stars continued to stream behind the name. The combat clock waited.

Holding Space through a jump was common. If we treated that as a request to skip, the people most likely to need a breather would never see the card. A fresh press could dismiss it. Holding fire let the countdown finish and shooting resume on its own.

![The Umbra sector card followed by the rotating rings of the Orrery](figures/p07-umbra.png)

*P07 model stills. The Umbra introduction and the Orrery. The diamonds at the rim identify the lanes that can score a hit.*

### Making room for a fourth sector

P06 had spent 12 MiB on two flights. The lab reconstructed all 384 playfields with a full image and lists of changes grouped eight frames to a bank. The same pictures now fit in 6 MiB. The released P07 used the idea to fit **three flights and 640 frames** in 10 MiB. That left 2 MiB for a new guardian and its sky.

Umbra added 36 drones and a black hole surrounded by **the Orrery**. The 68882 supplied trigonometric values during setup. The 68000 used them to prepare gear rings that tipped, overlapped and passed behind one another. The stars appeared to bend around the center.

Each of four armor plates took five hits. A volley threatened four lanes a quarter-turn apart. The core reversed direction when it opened. The player could keep watching the same aiming marks learned in Halo, even as the mechanism filled the screen.

## P07A and P07B · A victory with one shield left

*Playability*

By P07 the spectacular fight was in sector four. Justin was having trouble getting past sector three. An accidental press of **Q** could also end the entire run while he was steering with his left hand.

P07A kept all 30 Rift drones and their approach speeds. It moved the first reinforcement from 0.40 to 0.46 seconds and widened the interval between later arrivals from 0.56 to 0.64 seconds. That cut the sustained arrival rate by 12.5%. Each sector now began with three pulses. A guardian returned one spent charge.

To quit during a fight the player had to pause with **P** and then press **Q**. Even holding Q down while pausing would not end the game. It took a fresh press.

![P07A exit report showing hexadecimal score 490C and one shield, with its memory audit](figures/p07a-reports.jpg)

*Justin’s P07A exit report and memory check. The hexadecimal score 490C is 18,700. The shield field reads 1.*

### How much help should a pulse give?

It took Justin six or seven tries. He reached Umbra, exhausted his charges during the drone wave and got one back for the Orrery. He finished the campaign with **106 of 108 drones**, all three guardians and a single shield. The breathing room in Rift had made the difference he wanted.

Then he asked to take one pulse away.

P07B kept the timing and started each sector with two charges. A player could spend one freely and recover it at the guardian. Spending both meant meeting the boss with one. The archived tests cover the revision, but we have no separate physical result for P07B. Justin’s next idea gave the player that choice on the title screen.

## P08 · Let the sun show the damage

*Totality*

In Justin’s P07A footage, four hits remaining and one hit remaining looked much alike. The collapse that followed was easy to read. We borrowed its changing silhouette for the fight itself.

![Three stages of the final encounter, from the armored Orrery to one remaining core hit](figures/p08-eclipse.png)

*P08 model stills. The plates give way and the shadow grows until a single hit remains.*

The new fight was called the **Living Orrery**. When a plate broke, it spun away from the position where the player had hit it. When the last one went, the rings parted. Each strike against the eight-hit core advanced an eclipse and raised the pitch of the warning. The final crescent snapped flat into a flash. Three expanding bursts scattered the mechanism.

A separate rendering experiment had found that two overlapping gear positions could make the 68000 inspect the same screen area twice. Avoiding duplicate comparisons in that trial raised the modeled rate during live armor and core combat from 17.90 to 19.24 fps. The experiment helped establish what was affordable before the final artwork went in.

### Three ways to play the same campaign

| Title key | Mode | Starting shields | Pulses per sector |
| --- | --- | --- | --- |
| 1 | Easy | 7 | 5 |
| 2 | Normal | 5 | 3 |
| 3 | Hard | 3 | 1 |

Space or a click picked Normal at the title. The three settings changed the player’s reserves. All 108 drones, the reinforcement schedule, the attacks, the guardian health and the scoring stayed the same. Each new sector repaired one lost shield up to the starting limit. Each guardian restored one spent pulse up to the selected maximum.

On Hard a player could spend the only charge in the wave and still enter the boss fight with one.

After the last replay, curved trails fell inward as the whole field folded into the black disk. The speaker swept down, then turned upward just as the last light went out.

## Inside Totality · What fit inside 62,080 bytes?

*Engineering*

The P08 download occupied 485 blocks of 128 bytes. It was smaller than P03B. On the XL, a 50,390-byte compressed stream expanded into a 114,654-byte game kernel. The machine then built much of what the player would see.

At startup the peripheral 68882 computed 128 sine samples. A quarter-turn offset supplied cosine. Thirty-three square roots helped determine how wide to draw each slice of the sun. The 68000 used these results to prepare the ring poses and eight stages of eclipse. It also handled all movement, collisions and damage.

### The full-memory layout

| Fast RAM | What it held |
| --- | --- |
| 1.75 MiB fixed | Program, stack, screens, sprites, routes and game state |
| 2.25 MiB fixed | 72 replay slots of 32 KiB, reused for each boss |
| 2 MiB fixed | 128 slots for the Orrery and lensed star patterns |
| 10 MiB banked | 80 banks, with eight flight frames per bank |

The flights lasted 192, 192 and 256 frames. A cratered rock passed in front of the stars on the first jump. A fractured moon crossed the next two. The ship passed in front of both.

![Two images from the cached flight past the fractured moon](figures/p08-flight.png)

*P08 model stills. The moving foreground and the ship share a flight prepared on the XL.*

The 1,792 KiB fallback could still play all four sectors. It drew hyperspace live, represented the Orrery with wire hoops and omitted the replays. The extra RAM bought the full presentation while the rules of the campaign stayed intact.

P08 fit 3,456 bytes below the project’s 64 KiB transfer ceiling. A 62,080-byte download could fill a 16 MiB machine with scenes because the XL did so much of the drawing before the player pressed Space.

## The last run · One shield, again

*Real hardware*

Justin chose Easy for P08. It was after midnight. He had forgotten to record the Orrery this time, but he photographed both pages of the exit report.

![The two P08 exit reports showing a hexadecimal score of 477C and a successful memory restore](figures/p08-reports.jpg)

*The two P08 report pages on Justin’s Macintosh XL. The footage used to design the eclipse was from P07A.*

The first page shows **0000477C** in the score field. That is 18,300 points. The drone count is **66** in hexadecimal, or 102. Each drone earned 100 points. Three guardians were worth 2,700 each, made up of four 300-point plates and a 1,500-point core. The numbers agree exactly. Once again he finished with one shield left.

| Physical run | Score | Active fps | Warden | Leviathan | Orrery |
| --- | --- | --- | --- | --- | --- |
| P06 | 12,300 | 23.1 | 28.1 | 18.3 | n/a |
| P07A | 18,700 | 24.9 | 32.8 | 21.6 | 20.5 |
| P08 Easy | 18,300 | 25.4 | 33.0 | 20.7 | 23.5 |

All three reports show zero dropped simulation ticks. P08 logged 1,778 floating-point commands with no reported FPU error. All 16,777,216 fast bytes and all 1,024 mapping tags were restored. The 50 Hz game clock and the number of pictures drawn per second tell us different things. The guardian columns include entrance and breakup. Active play excludes the flights, cards and replays.

Early that evening, the test was whether one shot would put 100 points on the screen. After midnight, Justin finished just six drones short of a perfect game. Justin had seen enough to make the call.

> “We should probably call Vortex XL finished, at least for now.”

## Sources and method · How to read the evidence

This account follows the December 20–21, 2026 play sessions in Pacific time. The test machine was a Macintosh XL with a Sigma Seven Systems XLerator, a 16 MHz 68000, a peripheral 68882, 16 MiB of accelerator RAM, 2 MiB of ordinary Lisa RAM, 3A ROMs and a 608 × 431 square-pixel monochrome display. All game audio came through the built-in speaker. Vortex XL did not use the LisaDAC.

### The development record

**P01 through P05.** Flight notes, source archives and PERFORMANCE.md document the early controls, geometry, screen updates and sound. The P03B Test Kit contains the twelve stress comparisons. The Shooter Comparison and P04C notes isolate the hull trail. The P05 notes explain the fourteen-bank limit.

**P06 and P07.** The Memory Lab, P06D1 survey, P06D2 full bank test and Binary Eclipse engineering notes trace the backup decision. The Sector Lab records the card and packing experiments. P07, P07A and P07B document the campaign and playability revisions.

**P08.** The feasibility study records what was visible in the P07A footage. The release guide, ENGINEERING.md, Build_Manifest.json and game sources document what went into Totality. The 22 archived release tests include scripted wins on Easy, Normal and Hard. Those pilots scored 18,900. Justin’s photographed run scored 18,300.

### Photographs and model output

Justin’s eight CRT photographs cover P06D1, P06D2 and the paired exit reports for P06, P07A and P08. The scores and rates in the preceding table come from those reports. The player’s observations come from his contemporaneous test notes. The illustrated edition uses the saved P08 title and stills from the project’s previews for scenes without a corresponding hardware photograph.

**Reading the display.** The report prints frame rates in decimal and most other counters in hexadecimal. DRONES DOWN on P08 reads 00000066. FAST BYTES RESTORED reads 01000000 and TAGS RESTORED reads 00000400. These are 102 drones, 16 MiB and 1,024 tags.

For this history we checked the archived SHA-256 lists against 1,780 entries in fifteen packages and read the recorded test results. The Sector Lab was reviewed separately. No new hardware run or simulation was performed. The hardware figures describe these individual sessions on Justin’s machine.

[Inspect the hardware reports and test notes](SOURCES.md) · [Back to Apple Lisa projects](../README.md)

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../ATTRIBUTION.md)
