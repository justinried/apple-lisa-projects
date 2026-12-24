# AetherWing XL · Sources and test records

[History](HISTORY.md) · [Project guide](README.md) · [Illustrated PDF](AetherWing_XL_Development_History.pdf)

Justin Ried’s December 16, 2026 development notes, launch recording, report photographs and four preserved releases form the record. Dates use Pacific time. The original packages remain outside this documentation directory. This page identifies their contents so a future maintainer can find the relevant test without relying on a conversation transcript.

## Release identity

Each archive is named `AetherWing_XL_Pnn_Source_and_Validation.zip`. These identifiers describe the raw 128-byte-block BLU payloads in the archives. The release checksums were compared with archived files during documentation. The checks described below come from the original runs.

| Build | Bytes | SHA-256 of the original payload |
| --- | ---: | --- |
| P01 | 31,616 | `71237542e1c83a92efa6b59fad7e01fc42d95513e10671b8d4719830a0840292` |
| P02 | 33,280 | `052596a80e89ba2377f709d20faf29549fa05528e5444233cabf41bba3fea495` |
| P03 | 33,280 | `562744d62ac402ef54fb912647068b2019f308efafda9a472a618ce72360806e` |
| P04 | 34,048 | `4d5afba0d70edd0b444d5f19312653f9393f76f8ed92d2f1bf388f4ac614aeeb` |

## Hardware record

| Record | What it supports |
| --- | --- |
| [P01 title](figures/p01-on-xl.jpg) | Still at 5 seconds from Justin’s `CRT_20261216_171543.mov`. The video shows BLU, preparation, the title and the return to the report. The lack of a keypress is Justin’s observation. |
| [Exit report](figures/p01-exit.jpg) and [memory report](figures/p01-memory.jpg) | Original photographs `CRT_20261216_171601.jpeg` and `CRT_20261216_171624.jpeg`, also preserved under `hardware/P01`. Error 35 is hexadecimal, decimal 53. The report lacks the underlying subcode. |
| P02 notes and `Recovery_Handoff.md` | Justin’s later confirmation that 04AZ resolved the Lisa Defender launch supersedes the demo’s pre-run release note. P02’s `docs/PROVENANCE.md` identifies the routines adapted from 04AW and 04AZ. |
| P03 notes and P04 README | The P03 checkpoint documents the successful P02 flight. The subsequent P04 package records P03 as playable. Neither gives a measured hardware frame rate. |
| P04 checkpoint | No surviving test in this record follows a pilot from launch to docking on the XL. |

## Reading the software tests

- [Camera and cockpit](HISTORY.md#p01--which-machine-drew-the-frame) draw on `game/logic.s`, `game/render.s`, `game/timing.s` and the FPU interface. The P01 notes record a clipped-span address fix, a division-overflow guard and more frequent clock sampling. Unrolling clears and copies and updating line addresses incrementally reduced one modeled combat-frame cost by 12.03%. The final case used 1,551,728 modeled CPU cycles before physical waits.
- [Timer comparison](HISTORY.md#p02--three-reads-of-a-moving-clock) uses `validation/platform_clock_regression.md`. Each binary ran through the same sampler with five timer rates. At each rate the test used one case without extra waits and four with added memory delays at phases 0, 31, 64 and 95. The P01 sampler returned error 12 in all 20 delayed cases. This does not recover the missing subcode from the XL.
- [Control changes](HISTORY.md#p03--what-should-the-left-hand-do) use the P03 change review, release summaries and keyboard decoding tables. The decoder ran 421 checks in P03 and 214 in P04. The packages exercised different sets of bindings and cases.
- [Bay plan](figures/berth.png) is a new scale drawing from P04’s `game/station.inc` at Y = 0. Increasing Z points right. The two paths illustrate the contact tests. They are examples, with no recorded flight telemetry. The axial bounds, order of the tests, launch delay and service rates come from that file. Fuel consumption and position updates come from `game/logic.s`.
- [Docked screen](HISTORY.md#p04--why-launch-needs-a-fresh-keypress) and the other monochrome game frames use the matching release’s `validation/captured.*.raw` files, decoded at 608 × 431, 76 bytes per scanline, zero lit. P01 shows combat and the two outcomes. P02 shows the 68882, fallback and pause. P03 and P04 show their own titles. The P04 combat and docking frames come from the current release captures. Historical P01 reference frames embedded in newer packages were excluded.

The archived tests ran assembled 68000 instructions under Musashi with modeled peripherals. P04’s `Validation_Summary.json` distinguishes eight prepared station and fuel scenarios from the two complete-image control tests. Both control cases include warm restarts and restoration. The software rebuild record is in `Rebuild_Validation.json`. Physical keyboard feel, speaker quality, bus waits and approach difficulty require separate observation.

[Back to the four-build comparison](HISTORY.md#flight-log--what-the-four-builds-establish)
