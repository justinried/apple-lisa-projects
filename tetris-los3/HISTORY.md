# Two versions of TETRIS for Lisa Office System 3

*QuickPort and Native ToolKit · Apple Lisa · September 2026*

[Illustrated PDF](TETRIS_Development_History.pdf) · [Project overview](README.md) · [Source notes](SOURCES.md)

Late in a game of TETRIS, the Lisa put up a warning. QuickPort was running out of room to save the picture in the window. Justin dismissed the warning and watched what looked like a high-speed replay of his own moves.

There was no replay feature in TETRIS.

The clue was in how QuickPort remembered what belonged in a window. A few days later, while rebuilding the game with Apple’s Lisa ToolKit, we would face a closely related question. How much work should the Lisa have to do to move four little blocks?

## Before the Desktop icon

This was Justin Ried’s first software project. Before tackling the Office System, he wanted to see if he could get a complete game running on his **Lisa 1 under Pascal Workshop 1.0**.

ChatGPT wrote the Pascal and helped interpret the compiler and linker diagnostics. Justin transferred each revision, built and tested it on the Lisa, reported what he saw and heard, and decided how the game should look and respond. The first series ran from TETRIS1 through TETRIS11. A selection of the surviving files shows how small some of those steps were.

| Workshop build | What we could test on the Lisa |
| --- | --- |
| `TETRIS00` | A preliminary QuickDraw test, before the eleven numbered game builds. |
| `TETRIS03` through `05` | Steer a piece, let it fall, detect a collision and leave it on the board for the next piece. |
| `TETRIS06` and `07` | Complete a row, clear it and play with all seven shapes. |
| `TETRIS08` and `09` | Track score, lines and levels, speed up the fall and show the next piece. |
| `TETRIS10` and `11` | End a game, restart, pause and finally hear a line clear in the sound build. |

By Friday night, `TETRIS11` was playable. In his [September 7 account on LisaList2](https://lisalist2.com/index.php?topic=840.msg6444#msg6444), Justin wrote, “I was stoked, to say the least.”

That Friday-night build became our reference. We could go back to a machine where rotation, stacking and line clearing already worked whenever a later build did something puzzling. There were still two Office System applications to come.

## Getting a window onto the Lisa 2/5

For the Office System work, Justin had [two volumes attached to a Lisa 2/5](https://lisalist2.com/index.php?topic=840.msg6453#msg6453). The built-in parallel port served Lisa Office System (LOS) 3.0. A parallel expansion card served Workshop 3.0. He sent Pascal source from his laptop at 300 baud to avoid dropping characters.

The archived QuickPort release source is 29,640 bytes. Assuming ten bits per byte over a 300-bit-per-second link, a single uninterrupted transfer would take **16 minutes and 28 seconds**. Only then could Justin compile, link and test the change. He estimated he had spent 30–35 hours on the project by the first LOS release.

An early attempt to launch the application dropped the Lisa back to ROM with error `10201`. Even a diagnostic build with an empty `Draw` method failed. There was little point in debugging how the blocks were drawn when the failing program drew none.

A [2014 note from Tom Stepleton](https://lisalist2.com/lisalist1/2317.html) explained why the origin of two apparently familiar files mattered. Copies of `TKLIB.OBJ` and `TK2LIB.OBJ` supplied on the ToolKit 3 disks could produce applications incompatible with LOS 3.0. He recommended the versions on the Workshop disk containing QuickPort.

Justin rebuilt Workshop 3.0 from the archived disks at Bitsavers, keeping the installation to QuickPort and the appropriate libraries. A tiny test opened a Lisa window and drew a title and an empty playfield. Several parts of the installation had changed, so we couldn’t pin error `10201` on a single file. We now had a working environment and a small program that could prove it.

## QuickPort · Getting one move right

In Workshop, `TETRIS11` initialized QuickDraw and opened its own graphics port. QuickPort did both for `QPTETRIS`, so the test could draw straight into the window. By release, Justin could install the game with `InstallTool` as Tool 556, open it from a T-shaped Desktop icon and play in a window titled **TETRIS**.

The screen presented its own puzzle. The Lisa’s pixels were taller than they were wide. The Workshop game used a 16 × 16 pixel cell. A QuickPort experiment tried 17 × 15, and the release settled on **18 × 15**. The internal grid disappeared, leaving outlined blocks against a dark field and fewer marks to restore when a piece moved.

The early `GRAVITY` build erased the falling piece and drew it again at its new position. Imagine sliding a horizontal four-block bar one square to the right. Three squares stay occupied. Erasing all four and drawing all four again gives those three squares an opportunity to flicker.

The `DIFFREDRAW_GRAV180` build introduced a better way to handle that move. Compare the cells occupied before and after the move. Erase the one square the bar left behind and draw the one it entered. The middle three stay on the screen. The release kept this idea in a procedure called `MoveDraw`.

### Three ways to press K

Tap **K** and the piece steps down one row. Hold it for 200 milliseconds and the program starts requesting steps at 50-millisecond intervals. Tap twice quickly and the piece drops all the way. Once a single key meant three things, knowing when it came back up mattered as much as knowing when it went down.

The `INPUTFLUSH` experiment drained queued keystrokes and briefly suppressed new input after landing. The release also checked the physical key. If the player was still holding **K** when a piece landed, the next piece waited for the key to come up before accepting another drop.

### The game that appeared to play itself

QuickPort recorded drawing operations in a QuickDraw Picture so it could reproduce the window. A ten-by-twenty board always had 200 cells. The record of every block erased and painted grew with every move, even when the board ended up nearly empty. During longer games it approached QuickPort’s roughly 32 KB limit. Playing back that growing list of drawing operations could explain the strange sight of old moves flashing past after the warning.

The `GRAFPIC_CHECKPOINT` experiment took advantage of something the game already knew. It could reconstruct the entire screen from its current state. In the release, `LandPiece` called `CheckGrafPicture` after the next piece appeared. That routine read `QPGrafPicSize`. Above 20,000 bytes, `RefreshScreen` erased the entire port, starting a fresh Picture. It drew the settled blocks, current piece, preview and statistics once.

The player could see a brief refresh, but a long session could continue. Whenever the Picture filled up again, the board and piece data were enough to start a fresh one.

### Eight characters and a change of units

Two more surprises turned up as we put the finishing touches on QuickPort 1.0.

- **Blinking GAME OVER.** The names `gameOver`, `gameOverVisible` and `gameOverBlink` all began with the same eight characters. That was all this Lisa Pascal compiler distinguished. The release uses `gameOver`, `goVisible` and `goBlink`.
- **Line-clear sound.** The Workshop version passed a frequency to `Tone`. QuickPort’s hardware unit offered `Beep`, which wanted a period in microseconds. The `LINECLEAR_SOUND_FIX1` revision changed both the routine and the units.

## Native ToolKit · What the keyboard revealed

The goal of the rewrite was to keep the game’s controls and behavior while removing its dependence on the QuickPort runtime. The finished QuickPort source proved its value almost immediately. As Justin described in his [September 10 follow-up](https://lisalist2.com/index.php?topic=840.msg6479#msg6479), the original ChatGPT session ended early in the rewrite. The new session had an incomplete picture of the first release. Uploading that exact source recovered the details we needed to preserve.

We built the second version around Apple’s `1Boxer` sample. It already knew how to create a ToolKit application, open a window and deliver keystrokes to a selection. We could start by testing how a single piece moved on a 5 MHz Lisa.

The first tests were promising. In `PERF1B`, gravity ran while the application was idle. On the Lisa, **J** and **L** moved the piece immediately, **I** rotated it and the surrounding window stayed steady.

Then we tried an experiment. In `PERF2A`, two modes told ToolKit which part of the display needed repainting. ToolKit calls this *invalidation*. Looking at the screen, it was hard to tell the modes apart. Playing a few moves made the difference obvious.

| Mode | What we asked ToolKit to do | What happened on the Lisa |
| --- | --- | --- |
| A | Mark one rectangle enclosing both positions of the piece. | Movement looked clean and the controls remained responsive. |
| B | Mark each individual cell that changed. | The picture looked much the same, but keyboard response suffered. |

The test showed that counting pixels could lead us to the wrong choice. Mode B did extra work to identify the cells and submitted several requests to ToolKit. We could feel the combined cost at the keyboard. We had no separate measurement of how much time each operation took.

### Keeping the stack intact

As we added the rest of the game, a different problem appeared. Parts of a moving piece could disappear. The `GAME1C` fix restored the complete active piece. Once we had stacks of settled blocks, we discovered that a redraw could also leave holes in the stack. In `GAME2A` we used the board to restore every locked block inside the affected rectangle, then painted the active piece. The missing blocks were back.

### Getting the full controls to compile

The **K** gestures needed a way to tell whether a key was physically down. Importing the hardware interface, `HWINT`, into the main ToolKit unit produced a duplicate identifier error. We put those calls in a small Pascal unit named `U1KEYS`. The game could ask for a key’s state without importing every hardware name into the same place.

Adding a unit exposed a gap in the build environment. The normal Boxer build had worked, but the extra unit listed in `X1BOXER.TEXT` required a helper called `TK/XRead.TEXT`. Justin found it on ToolKit 3.0 Disk 3.

The native source also shows a less obvious constraint. ToolKit objects could move in memory during a method call. The compiler objected when one statement both called `PieceFits` and assigned the result through the movable handle `SELF`. The release saves the result in `spawnFit` first, then updates the game-over flag in a separate statement.

### GAME3B brought a QuickPort idea back

When the full drop controls were working, the double tap became a particularly good test of responsiveness. The early native game flickered and lagged enough to make the timing hard to get right.

In `GAME3A`, moving a piece still meant marking a rectangle for ToolKit to repaint. In `GAME3B`, the movement routine called `FastMove`. Following a technique in Boxer, it used `OnAllPadsDo` to draw immediately in the correct graphics port. The drawing routine, `DrawDiff`, followed the same rule as QuickPort’s `MoveDraw`. For our sliding bar, erase one block and draw one block.

That distinction explains how we could keep the best part of Mode B. We could paint just the changed cells ourselves without asking ToolKit to manage a separate redraw request for each one. The ordinary ToolKit `Draw` method remained available to reconstruct the view when needed.

ToolKit already delivered characters through `KeyChar`, but `GAME3A` also polled both **K** and **P** on every idle pass. In `GAME3B`, the game checked those physical keys only while tracking a hold or waiting for a release. On the real Lisa, Justin reported that the redraw and input-lag problems were gone. The final `GAME5` build kept that movement routine. Even the key combination for a hidden dedication screen was checked only ten times a second.

## Matching the pace of the first game

We wanted the more responsive game to give the player the same thinking time. Both implementations had used the number 126 for level-one gravity. In QuickPort it was a count of passes through the main loop. In the Native ToolKit game it was a time interval in hundredths of a second. Copying the number changed the pace.

| Build | Level-one gravity setting | Observed first fall on the Lisa |
| --- | --- | --- |
| QuickPort 1.0 | Loop counter threshold of 126 | Just over 18 seconds |
| Native ToolKit GAME3A | 126 hundredths of a second per step | About 22 seconds |
| Native ToolKit GAME3B | 104 hundredths of a second per step | About 18 seconds |

The piece took about as long to reach the bottom in both finished designs. The improvement was what happened when the player pressed a key on the way down.

## What the real Lisa caught before release

Clearing four lines was supposed to produce four distinct tones. Justin heard one high sound. The native hardware routine returned while the speaker was still playing, so each new request could cut off the one before it. In `U1KEYS`, `PlayTone` now waits for the duration of a tone. The scoring routine leaves a short gap between calls. That wait happens only when lines clear.

The display gave us one last reminder about those tall pixels. The cathedral towers looked too thin on the Lisa, so we shortened and widened them. The normal `Draw` method paints the skyline. Moving a piece never asks the Lisa to redraw a cathedral. The blinking GAME OVER message also has its own small drawing routine.

For the native release, we left the first two lines of `X1BOXER.TEXT` blank on purpose. The builder could supply the Tool ID and destination volume to `TK/MAKE`. Justin used **557**, leaving QuickPort’s **556** available alongside it. Someone rebuilding the application could choose a free ID and give the icon the matching number without editing the Pascal.

## One more test, on somebody else’s Lisa

On September 10, LisaList2 member bmwcyclist reported that TETRIS would not launch on a Lisa 2/10. By the next morning, the same problem had turned up on a LisaFPGA. Was Office System 3.1 the problem? Justin [tested a fresh LOS 3.1 installation](https://lisalist2.com/index.php?topic=840.msg6499#msg6499) and the game ran. Keeping the same machine and game image, bmwcyclist switched boot volumes. TETRIS ran there too. The tester [confirmed that the original volume was missing libraries](https://lisalist2.com/index.php?topic=840.msg6504#msg6504).

That last test echoed the first. Early on, a working game in Workshop helped us question the build environment. This time, a working copy on a second boot volume helped two people narrow down a failure without changing a line of Pascal.

## Sources and credits

Justin’s [original account and discussion](https://lisalist2.com/index.php?topic=840.msg6444#msg6444) credit the Lisa community, including sigma7, Tom Stepleton and AlexTheCat123. The September 10 reply combines Justin’s release announcement with a technical recap by ChatGPT. The build names below come from the saved project files.

Both releases use the name **TETRIS 1.0**. The development system and the Tool ID used for testing distinguish the two.

- **Pascal Workshop 1.0.** The early QuickDraw test in `TETRIS00-from-Lisa.txt` and the surviving `TETRIS03` through `TETRIS11_SOUND_CR.txt` snapshots trace the engine’s development.
- **QuickPort, Tool ID 556.** The release file `TETRIS_1_0_LOS3_SOURCE_CR.TEXT` contains `MoveDraw`, `LandPiece`, `CheckGrafPicture` and the main loop. Earlier `QPTETRIS` snapshots preserve the individual experiments.
- **Native ToolKit, tested with Tool ID 557.** In `TETRIS_NATIVE_LOS3_RELEASE_1_0_SOURCE.zip`, `README.TEXT` identifies the tested build and explains how to supply a Tool ID at build time. `U1BOXER.TEXT` records the timing comparison. `U1BOXER2.TEXT` contains the movement, drawing and keyboard methods.
- **Hardware observations.** Justin’s September 2026 play tests document the PERF2A comparison, the missing blocks, the GAME3B response and the calibrated first fall. The timing observations describe game pace. The available test notes give no measured figure for key-to-screen latency.

[Explore the source notes and hardware tests](SOURCES.md) · [Return to Apple Lisa projects](../README.md)

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../ATTRIBUTION.md)
