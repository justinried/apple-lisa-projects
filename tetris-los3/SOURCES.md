# TETRIS · Source notes and hardware tests

[Development history](HISTORY.md) · [Compare the releases](README.md) · [Illustrated PDF](TETRIS_Development_History.pdf)

The history draws on three kinds of evidence. Source files tell us what a build did. Justin Ried’s play tests tell us what he saw and heard. The public discussion adds a second tester’s results and identifies the development tools and hardware in use. The filenames below identify the copies examined for this history.

## Contemporary accounts

| Date | Account | What it adds |
| --- | --- | --- |
| October 29, 2014 | [Tom Stepleton on developing Office System applications](https://lisalist2.com/lisalist1/2317.html) | How to choose the Workshop copies of the ToolKit libraries for LOS 3.0. |
| September 7, 2026 | [Justin’s first release post](https://lisalist2.com/index.php?topic=840.msg6444#msg6444) | Lisa 1 origins, collaboration, installation, the saved Picture warning and the QuickPort release. The post was later edited to point readers to the native build. |
| September 7 | [Development setup and time estimate](https://lisalist2.com/index.php?topic=840.msg6453#msg6453) | The Lisa 2/5, its two parallel connections and the 300-baud transfers. The 30–35 hour estimate predates the completed rewrite. |
| September 10 | [Native ToolKit release and technical recap](https://lisalist2.com/index.php?topic=840.msg6479#msg6479) | Justin’s report on the 5 MHz Lisa, followed by the ChatGPT recap of the build, rendering, keyboard and sound work. |
| September 11 | [Fresh LOS 3.1 test](https://lisalist2.com/index.php?topic=840.msg6499#msg6499) and [tester’s resolution](https://lisalist2.com/index.php?topic=840.msg6504#msg6504) | Switching boot volumes helped isolate a launch problem to an installation missing libraries. |

## How to follow the changes in the source

### Pascal Workshop 1.0

The preliminary `TETRIS00-from-Lisa.txt` exercises QuickDraw. The numbered source snapshots from `TETRIS03_CR.txt` onward show the game growing from a keyboard test into a complete engine. Compare `TETRIS11_CR.txt` with `TETRIS11_SOUND_CR.txt` to see where line-clear sound entered. The latter initializes QuickDraw and opens its own port. The first `QPTETRIS_CR.TEXT` works in the port QuickPort provides.

### QuickPort · Tool 556

For the intermediate builds in this table, insert the build name between `QPTETRIS_` and `_CR.TEXT`. The final file is `TETRIS_1_0_LOS3_SOURCE_CR.TEXT`.

| Builds | What to compare |
| --- | --- |
| `ASPECT_17x15`, `DARK_UI`, `INTERACTIVE_NOGRID` | Cell width, cell height and removal of the grid. |
| `GRAVITY`, `DIFFREDRAW_GRAV180` | `ErasePiece` and `DrawPiece` give way to `MoveDraw` and cell membership tests. |
| `INPUTFLUSH`, release | Follow `LandPiece` through the keyboard flush and check when the next piece can accept **K**. |
| `GRAFPIC_CHECKPOINT`, release | `CheckGrafPicture` compares the Picture size with 20,000. `RefreshScreen` reconstructs the scene. |
| `BLINK_GAMEOVER`, release | Compare the first eight characters of the three original game-over names with the revised names. |
| `LINECLEAR_SOUND`, `LINECLEAR_SOUND_FIX1` | Compare the units expected by `Tone` and `Beep`, and the waits between sounds. |

### Native ToolKit · tested as Tool 557

| Source | What to compare |
| --- | --- |
| `U1BOXER2_PERF2A_CR.TEXT` | `InvalTransition` chooses one enclosing rectangle or the individual cells found by `CellDiff`. |
| `U1BOXER2_GAME2A_SAFE_CR.TEXT` | The redraw restores locked blocks inside the affected area before repainting the moving piece. |
| `U1BOXER2_GAME3A_CR.TEXT` and `U1BOXER2_GAME3B_FIXED_CR.TEXT` | Compare `TryMove`, `TryRotate` and `IdleTick` for the changes in drawing and key polling. |
| `U1BOXER_GAME3A_CR.TEXT` and `U1BOXER_GAME3B_CR.TEXT` | The level-one interval changes from 126 to 104 centiseconds. The latter file records the observed fall times. |
| `U1BOXER2_GAME5_CR.TEXT` | The gameplay implementation matches the release copy of `U1BOXER2.TEXT` after normalizing line endings. |

Inside `TETRIS_NATIVE_LOS3_RELEASE_1_0_SOURCE.zip`, the build notes in `README.TEXT` explain the two blank lines in `X1BOXER.TEXT`. They leave the Tool ID and volume to the build command. `U1KEYS.TEXT` isolates the hardware interface and handles tone duration. `U1BOXER2.TEXT` contains both the immediate movement routine and the ordinary ToolKit view redraw.

## Interpreting the results

- **Serial transfer.** At an assumed ten bits per byte, the 29,640-byte QuickPort source would take 988 seconds over an uninterrupted 300-bit-per-second connection. This is an estimate for a full transfer. The historical account gives no stopwatch result for that file.
- **First fall.** At level one, leave the first piece untouched and time its descent to the bottom. QuickPort took just over 18 seconds, GAME3A about 22 and GAME3B about 18. The source constants use different units across the two implementations.
- **Keyboard response.** Justin compared the two PERF2A modes by playing on a Lisa. GAME3B changed both rendering and polling. The results support a responsiveness improvement, with no measured speed multiplier or separate timing for either change.
- **Launch failures.** The early ROM error and the later LOS 3.1 report were separate events. The first cleared after a fresh development setup. The second followed a particular boot volume.

[Return to the history](HISTORY.md)
