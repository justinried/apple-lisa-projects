# TETRIS for Lisa Office System 3

[Read the development history](HISTORY.md) · [Open the illustrated PDF](TETRIS_Development_History.pdf) · [Check the sources](SOURCES.md)

In September 2026, Justin Ried built two Lisa Office System applications with the same name and version number. Both let the player tap **K** to move down a row, hold it for a soft drop or double-tap for a hard drop. Getting the second application to recognize that double tap reliably became a test of the entire drawing system.

## Which TETRIS is which?

| | QuickPort 1.0 | Native ToolKit 1.0 |
| --- | --- | --- |
| First shared on LisaList2 | [September 7](https://lisalist2.com/index.php?topic=840.msg6444#msg6444) | [September 10](https://lisalist2.com/index.php?topic=840.msg6479#msg6479) |
| Tool ID used by Justin | 556 | 557, supplied at build time |
| Drawing a move | `MoveDraw` compares the old and new cells. | `FastMove` calls `DrawDiff` directly in the drawing port. |
| Rebuilding the display | Start a fresh QuickDraw Picture when the saved one grows too large. | Let the ToolKit view reconstruct the scene when a redraw is needed. |
| Timing the fall | Count passes through the game loop. | Compare elapsed time in hundredths of a second. |
| First untouched piece at level one | Just over 18 seconds | About 18 seconds after calibration |

A similar fall time gave players about the same time to think. The improvement Justin felt in the native release came when he tried to steer, rotate or drop the falling piece. The tests recorded no numerical measure of keyboard latency.

## Follow the experiments

1. [Pascal Workshop on the Lisa 1](HISTORY.md#before-the-desktop-icon) gave the project a working game to test against.
2. [Getting the first window to open](HISTORY.md#getting-a-window-onto-the-lisa-25) took a fresh Workshop installation and a note from 2014.
3. [QuickPort’s apparent replay](HISTORY.md#the-game-that-appeared-to-play-itself) revealed how much drawing history a small board could accumulate.
4. [The two drawing modes](HISTORY.md#native-toolkit--what-the-keyboard-revealed) looked much the same. The keyboard told them apart.
5. [The GAME3B breakthrough](HISTORY.md#game3b-brought-a-quickport-idea-back) brought differential drawing into the native application.
6. [Calibrating the first fall](HISTORY.md#matching-the-pace-of-the-first-game) restored the original pace on real hardware.

The Workshop builds were the starting point for both applications. This directory contains their development history and evidence notes. It includes no Pascal source, executable programs or disk images.

[Back to Apple Lisa projects](../README.md)

[Project credits and reuse](../ATTRIBUTION.md) · [License guide](../LICENSE)
