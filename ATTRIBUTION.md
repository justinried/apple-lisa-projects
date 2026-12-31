# Credits and reuse

[Apple Lisa Projects](README.md) · [License guide](LICENSE)

**Justin Ried · 2026**

Justin chose the projects, set their design goals and tested successive builds on his Apple Lisa and Macintosh XL. He photographed the displays, recorded the sound, reported what worked and decided what to change. He reviewed the development histories.

OpenAI’s **ChatGPT** helped write code, interpret compiler and linker errors, design software tests, analyze recordings and draft the histories. For example, ChatGPT wrote the Pascal for [TETRIS](tetris-los3/HISTORY.md). Justin transferred each revision, built it on the Lisa and played it. In [Vortex XL](vortex-xl/HISTORY.md), a scripted pilot made a difficult scene repeatable in software. Justin’s play sessions established how the controls felt on the actual machine.

## How to give credit

You can share and adapt the original documentation and images under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/), including for commercial use. Credit **Justin Ried**, link to the source when practicable, include the license or a link to it and identify changes. Keep any supplied copyright, license and warranty notices and earlier modification credits. The [full terms](LICENSES/CC-BY-4.0.txt) apply. The credit goes to Justin Ried. No separate credit to ChatGPT is required.

### Sharing an article

> [Lisa Unbound — From First Light to Lisa Defender](https://github.com/justinried/apple-lisa-projects/blob/main/lisa-unbound/HISTORY.md), © 2026 Justin Ried, [Apple Lisa Projects](https://github.com/justinried/apple-lisa-projects). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

### Adapting a figure

If you crop a chart and label a result, a caption like this gives the reader a way back to the original.

> Adapted from [LisaVox XL, P10 recording analysis](https://github.com/justinried/apple-lisa-projects/blob/main/odyssey-xl/lisavox-xl/data/p10-analysis.png), © 2026 Justin Ried, [Apple Lisa Projects](https://github.com/justinried/apple-lisa-projects). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cropped and annotated.

### Reporting a measurement

If you use the measurements or repeat an experiment, a citation is appreciated and voluntary. Give the build, test conditions and source table so someone else can reproduce the comparison.

> Justin Ried, [LisaVox XL, P07 frequency sweeps](https://github.com/justinried/apple-lisa-projects/blob/main/odyssey-xl/lisavox-xl/data/p07-sweeps.csv), 2026. In the 500–800 Hz sweep at 7,580 samples per second, moving the microphone from the front to the side raised the 659 Hz reading by 13.22 dB relative to the 440 Hz reference.

You can draw a new graph from those numbers without an attribution requirement. If you adapt the original graph, use the figure credit and describe your changes.

## Acknowledgments

- **LisaDAC and Lisa sound.** Daris A. Nevil designed the original LisaDAC. [warmech’s LisaDAC archive](https://github.com/warmech/lisa-lisadac) preserves hardware information and the designer’s commentary. Tom Stepleton’s [Lisavox](https://codeberg.org/stepleton/lisavox) informed the early speaker experiments.
- **Odyssey XL.** James MacPhail of Sigma Seven Systems Ltd. created the XLerator. The [flight history](odyssey-xl/HISTORY.md) also thanks the LisaList2.com community. The [source notes](odyssey-xl/SOURCES.md) identify the X/ProFile conversion and emulation tools.
- **X/ProFile Utility.** James MacPhail of Sigma Seven Systems Ltd. created the [X/ProFile](http://sigmasevensystems.com/xprofile.html). His public-domain CF Card Tool 1.4 and ProFile converter 1.1 provided the starting points for the [Mac utility](xprofile-utility/HISTORY.md). Justin Ried directed development, captured the Mac screens and tested cards on his Macintosh XL. OpenAI’s ChatGPT assisted with the code, interface, tests, release materials and history. The community utility is independent of Sigma Seven Systems Ltd.
- **Lisa Office System.** Justin’s [LisaList2 account](https://lisalist2.com/index.php?topic=840.msg6444#msg6444) credits sigma7, Tom Stepleton and AlexTheCat123. Tom’s [Workshop library notes](https://lisalist2.com/lisalist1/2317.html) helped with the ToolKit build. Reports from bmwcyclist and other LisaList2 members helped narrow down a launch problem on Office System 3.1.
- **Lisa artwork.** The script in Lisa Unbound is Apple Computer’s wordmark. The [artwork notes](lisa-unbound/SOURCES.md) trace the vector reference to Wikimedia Commons and Rocky Bergen’s Lisa 1 papercraft. Third-party artwork, names and marks remain subject to their own terms.

## Sources for each history

| Project | What you can trace |
| --- | --- |
| [LisaMusic](lisamusic/SOURCES.md) | LisaDAC driver, playback beside LisaWrite, import limits and P06A2 checksums |
| [Lisa Unbound](lisa-unbound/SOURCES.md) | Photographs of the Macintosh XL and frames captured in software tests |
| [Odyssey XL](odyssey-xl/SOURCES.md) | LisaDAC recovery trials, CRT flight logs, boot timings and release comparisons |
| [LisaVox XL](odyssey-xl/lisavox-xl/SOURCES.md) | Listening sessions, measurement charts and LisaDAC playback on the XL |
| [TETRIS](tetris-los3/SOURCES.md) | QuickPort and Native ToolKit releases, hardware tests and contemporary LisaList2 posts |
| [AetherWing XL](aetherwing-xl/SOURCES.md) | The first hardware launch, the timing repair and the simulated docking tests |
| [Vortex XL](vortex-xl/SOURCES.md) | Hardware photographs, recorded scores and software checks |
| [X/ProFile Utility](xprofile-utility/SOURCES.md) | Mac screenshots, tagged ProFile records, card comparisons and the notarized 1.0 release |

For software, follow the [license guide](LICENSE). Future original software releases use the [MIT License](LICENSES/MIT.txt) by default. The existing [measurement script](odyssey-xl/lisavox-xl/data/check.py) retains the [Unlicense](LICENSES/Unlicense.txt). Earlier permissions and public domain dedications remain intact.
