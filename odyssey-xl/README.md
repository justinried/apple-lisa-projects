# Odyssey XL · Macintosh XL

[Read the history](HISTORY.md) · [Illustrated PDF](Odyssey_XL_Development_History.pdf) · [Photographs and measurements](SOURCES.md)

![Odyssey XL 1.0 Final Flight Deck with hardware checks and controls](figures/menu.png)

*The Flight Deck, captured in the Final software test.*

Press **P** and let the pilot fly. A little over a minute out, a pair of suns comes into view. Two ships draw alongside. Tap **Space** when they settle, or leave the keyboard alone and let the leader take the formation through the roll.

Odyssey XL is an autonomous spaceflight for a square-pixel Macintosh XL. It runs directly from a cold boot. The LisaDAC plays five pieces of music in two arrangements. The built-in speaker takes over for encounters. The flight continues until you ask to come home.

## Follow the builds

| Builds | A way into the story |
| --- | --- |
| [P01–P03](HISTORY.md#p01-to-p03--a-pilot-who-needs-no-help) | The silent fighter, fewer stars and two ships with different voices |
| [P04–P05A](HISTORY.md#p04-and-p05--someone-to-fly-with) | New Horizons, Wingmen and a clock that needed watching |
| [P06](HISTORY.md#p06--a-frame-was-too-long-to-wait) | Servicing seven audio pages while the 68000 drew one picture |
| [P07A–M](HISTORY.md#p07a-to-p07m--what-a-short-run-missed) | A faster flight and the first ten-play endurance test |
| [P07N–X](HISTORY.md#p07n-to-p07x--ask-the-card-a-question) | Comparing timing misses with a player that stopped making progress |
| [P07Y–Z](HISTORY.md#p07y-and-p07z--the-seventh-restart) | Six deliberate interruptions and one real one |
| [P08 · Continuous Flight](HISTORY.md#p08--stop-when-you-want-to) | How to end a song halfway through a page |
| [P09–P10](HISTORY.md#p09-and-p10--let-the-rocks-have-the-screen) | Deep Sky Drift, Interception and a use for silence |
| [P11–P12](HISTORY.md#p11-and-p12--a-reason-to-linger) | Open Skies, Living Worlds and the eclipse |
| [P13–P14](HISTORY.md#p13-and-p14--the-first-boot-from-disk) | Deep Space Radio, First Light and a bootable X/ProFile card |
| [P15 · Departure](HISTORY.md#p15--three-waits-and-a-handful-of-stars) | A faster launch and a dark planet |
| [P16 · Midnight Radio](HISTORY.md#p16--bringing-night-flight-home) | An old favorite returns, along with the barrel roll |
| [P17 · Deep Sky](HISTORY.md#p17--eight-skies-in-three-legs) | The eight destinations in flight order |
| [P18–P19](HISTORY.md#p18-and-p19--where-did-the-suns-go) | Formation cameras and the Homebound flight card |
| [RC1, RC2 and 1.0 Final](HISTORY.md#release-candidates--the-last-line) | One line of help and the comparison with RC2 |

## At the keyboard in 1.0

| Key | Action |
| --- | --- |
| P | Launch from the Flight Deck. |
| J / K | Lower or raise the music in ten-point steps. A cold boot starts at 80%. |
| Space | Roll in clear cruise, alone or with the escorts in the regular view. A held key does not repeat. |
| H | Hide or restore the flight hints and volume display. The controls stay active. |
| Q | End the flight. Leave power on while Odyssey restores memory and checks the audio. |
| D | Switch between the flight card and the detailed report after a clean stop. |
| R | Return to the Flight Deck after a clean stop. The volume and hint settings carry over. |

## The test machine

Justin’s Macintosh XL has the 608 × 431 square-pixel display, 2 MB of Lisa RAM, a 16 MHz XLerator with 16 MB of fast RAM, a 68882 and a LisaDAC 1.1 in slot 3. The standalone disk targets XLerators with at least 4 MB of fast RAM. The Flight Deck reports the region it checked, not the total installed.

The early builds arrived via BLU. P13 onward could boot from the internal X/ProFile. This directory documents the development. The distribution archives, music and program binaries are separate.

## Two related histories

- [LisaVox XL · From hiss to Overtones](lisavox-xl/HISTORY.md) follows the listening tests that led to the Z80 player.
- [How Odyssey XL kept the LisaDAC playing at six frames per second](Odyssey_XL_LisaDAC.md) documents the P06D27 test in detail.

[Apple Lisa Projects](../README.md) · [Source notes](SOURCES.md)

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../ATTRIBUTION.md)
