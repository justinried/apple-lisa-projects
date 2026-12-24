# LisaVox XL · Evidence index

[Read the development history](HISTORY.md) · [Inspect the data](data/README.md)

The build guides say what we aimed to test. Later session charts show what happened on the Mac XL. The technical notes describe software tests, including failures introduced on purpose. The archive names below identify the original records. They are not downloads of the programs.

## The earlier Lisa Unbound tests

The December 15, 2026 documents `Project_Notes_04AC.md` and `Test04AC_Three_Cold_Boot_Controls_Report.md` record the 04AA timeout, the AB/AC comparison and the proposal for autonomous playback. The opening comments of the P05 and P10 Z80 generators identify 04AC as their starting point.

## LisaVox XL archive trail

Each build has an archive named `LisaVox_XL_Pnn_Source_and_Validation.zip`, where Pnn is the build in column one. The dates below are when the source packages were saved in Pacific time. They are not exact recording times. Refer to `README.md` and the indicated section of `ENGINEERING.md` inside each archive.

| Build | Saved | Engineering section | Session evidence |
| --- | --- | --- | --- |
| P01 | Dec 21 | Timing | [Emulated player](figures/p01-matched.png) and listening notes |
| P02 | Dec 21 | Controlled comparison | [Recording chart](figures/p02.png) |
| P03 | Dec 21 | Calibration and controlled variables | [Recording chart](figures/p03.png) |
| P04 | Dec 21 | The controlled comparison | [Recording chart](figures/p04.png) |
| P05 | Dec 21 | What runs where | [Recording chart](figures/p05.png) |
| P06 | Dec 21 | Timing experiment | [Recording chart](figures/p06.png) |
| P07 | Dec 21 | Timer and streaming | [Recording chart](figures/p07.png) |
| P08 | Dec 21 | Timing and sample ownership | [Recording chart](figures/p08.png) |
| P09 | Dec 21 | Music and test signals | [Recording chart](figures/p09.png) |
| P10 | Dec 22 | Recording-based model and limitations | [Recording chart](data/p10-analysis.png) |

The [P10 results screen](figures/p10-high.png) and P01 screenshot are archived emulator frames. P05’s synth used a different arrangement from the PCM mix. The P08 sweep data contain no audio from the private third-party music excerpt.

## Checking continuity

We checked both speaker assets against the archived bytes. Compare the two digest columns across [P03–P10](data/speaker-checks.csv). P03 uses `assets/music2.cb2` and `assets/diag2.cb2`. The later builds use `assets/music1.cb2` and `assets/diag1.cb2`. The number is the asset suffix. It need not be the menu selection.

Compare P10’s `results/mastering.txt` entry for the high master with [the Odyssey digests](data/odyssey-checks.csv). P10’s `card/agent.py` corresponds to Odyssey’s `music/agent.py`. The host-side code evolved. A common master identifies the sample stream without implying an identical host program.

## Reading the Odyssey reports

The two physical displays were recorded on December 23. The figures above use ALL FRAMES in hexadecimal and AVG FPS in decimal. P06D27 shows 01DE frames and one T1 fix. P06D28 shows 01C9 frames, one dropped tick and no T1 fix. Both show 0DE2 pages played, 0DE200 samples, EABD checksum and zero underruns. Only P06D28 used the restored autonomous sequence. The photographs remain in the private test records.

## Credits and limits

The P01 engineering references credit [Tom Stepleton’s earlier work](https://codeberg.org/stepleton/lisavox) on the Lisa speaker. See the [hardware archive](https://github.com/warmech/lisa-lisadac) for the original LisaDAC and the reproduction. This account describes one particular accelerated machine. It makes no historical priority claim.
