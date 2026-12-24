# LisaVox XL · From hiss to Overtones

[Read the illustrated history (PDF)](LisaVox_XL_Development_History.pdf)

*An Odyssey XL development history · Macintosh XL · December 2026*

The timing counter read zero. We had moved the music player into the fastest memory in the Mac XL and eliminated every large delay it had been reporting. Yet as the last chord faded, the microphone picked up more sound around 8 kHz. For a few seconds, that fading chord told us more than the entire song.

We built LisaVox XL to give Odyssey XL, a spaceflight demo for the Macintosh XL, a soundtrack. We needed a way to listen to the computer without asking it to draw a starship at the same time. For ten builds, we kept returning to a short piece called *Night Flight*. We changed the way it reached the speaker, then the way we prepared the music itself.

## Before the first build

We already had a reason to be wary of sharing the machine. In an earlier Lisa Unbound graphics experiment, test 04AA passed, timed out after four audio blocks, then passed again. Display writes were already off. On December 15, three cold starts of 04AC, with arithmetic in place of the mesh work, each delivered all 8,192 samples. We still couldn’t identify the cause.

That left two promising ways forward. We could let the LisaDAC’s own Z80 processor play an entire arrangement by itself, or let the 68000 feed it a richer recording. First we wanted to hear how far the Mac XL could get with its built-in speaker circuit alone.

Our test machine was a square-pixel Macintosh XL with 2 MiB of Lisa RAM, a 16 MHz XLerator and 16 MiB of fast RAM. We loaded standalone programs through BLU. Starting at P05, we used a LisaDAC 1.1 in slot 3. The tests ran outside MacWorks and the Lisa Office System.

[Browse the measurements](data/README.md) · [Read the LisaDAC guide](README.md) · [Follow the flight tests](../Odyssey_XL_LisaDAC.md)

## Ten builds on the Mac XL

| Build | Experiment | Finding |
| --- | --- | --- |
| P01 | [Night Flight](#p01-night-flight) | The last bit lasted too long |
| P02 | [Quiet Flight](#p02-quiet-flight) | Silence made a sound |
| P03 | [Silent Horizon](#p03-silent-horizon) | Getting back to 440 Hz |
| P04 | [Deep Silence](#p04-deep-silence) | A perfect counter, a noisier fade |
| P05 | [First Contact](#p05-first-contact) | Two ways to give the Z80 a job |
| P06 | [Pure Signal](#p06-pure-signal) | The case for evenly spaced samples |
| P07 | [Beyond the Horizon](#p07-beyond-the-horizon) | The missing note moved |
| P08 | [Breaking the Sound Barrier](#p08-breaking-the-sound-barrier) | A second tone ran downhill |
| P09 | [Resonance](#p09-resonance) | How to hear a bass line |
| P10 | [Overtones](#p10-overtones) | Choosing the sound of the flight |

## P01 Night Flight

### The last bit lasted too long

We could hear the tune. We could also hear a wash of hiss behind it. Of three ways to play the same 24 seconds, only Matched sounded promising enough to keep.

The 2/10 speaker circuit gave us a peculiar instrument. The 68000 sent a byte to the Versatile Interface Adapter (VIA), which shifted the bits out in sequence. The circuit changed the speaker’s state on falling edges. What mattered was how long the speaker spent in each state.

Our loop allowed 80 VIA clock cycles per byte. Sending eight bits used 64 of them. The last state persisted through the 16-cycle gap, so it occupied three ordinary bit periods. A pattern designed around eight equal periods could sound quite different on the computer.

Balanced used the original pattern. Direct reused those bytes with slower shifting and reloaded as soon as the chip finished. Both sounded too hissy. Matched accounted for the long final state when it chose each pulse pattern. The hiss receded enough to hear the details of the arrangement, but it was still there. The 346,112-byte BLU transfer also took us well past the 64 KiB ceiling we had assumed in earlier builds.

**What the paced speaker loop was doing**

| Part of the byte | Duration | Share of byte time |
| --- | --- | --- |
| First seven states | 7 × 8 cycles | 70% |
| Last state, including the gap | 8 + 16 cycles | 30% |

*This is the timing model behind Matched. The listening comparison took place on the Mac XL.*

> We kept Matched as a reference. The next build would let us hear the difference between a silent passage and a speaker that had stopped switching.

![Emulated Night Flight player after a Matched pass](figures/p01-matched.png)

*P01 in the emulator. The listening impressions came from the physical machine.*

## P02 Quiet Flight

### Silence made a sound

For one second the playback loop kept running without repeatedly switching the speaker. For the next second it sent a pulse pattern meant to sound silent. The two seconds were easy to tell apart in one mode.

We left Matched in ordinary RAM as the control. Quiet used a more thorough search for pulse patterns on the development computer. Precision moved the original Matched data and playback loop into XLerator memory. That gave us separate tests of encoding and execution speed.

We appended eight seconds of diagnostics to *Night Flight*. After the two quiet intervals came reference tones at 440 and 659.26 Hz and a fading chord. Both fans were running. The idle sections gave us an estimate of what the room and machine sounded like between notes.

Quiet helped most during the fade. Precision logged fewer large timing corrections, yet during encoded silence a strong band appeared near 8 kHz. The reference tones exposed another problem. At 432.35 and 647.78 Hz, both were about 1.7% flat. We had a pitch error as well as a noise problem.

**Change in recorded 4–8 kHz energy relative to Matched**

| Passage | Quiet | Precision |
| --- | --- | --- |
| Whole piece | −0.6 dB | +1.3 dB |
| Low-treble passages | −1.6 dB | +2.3 dB |
| Fading chord | −2.9 dB | +1.8 dB |

*Estimated background power removed. This band also contains musical detail, so the levels alone cannot measure hiss.*

> We kept the recording as a clock reference and gave the encoder a specific band to target. Fast RAM still needed a fairer hearing.

[View the P02 recording analysis](figures/p02.png)

## P03 Silent Horizon

### Getting back to 440 Hz

The two test tones were flat by almost the same percentage. That gave us a way to correct the entire piece without changing the playback loop.

The original target was 16,200 command bytes a second. The recording implied an effective rate near 15,918.4. That estimate includes the recorder’s clock. We prepared the audio again at the measured rate and left the 68000 pacing at 80 VIA clock cycles per byte. The recorded A4 came back to 440.0 Hz.

Quiet II penalized pulse patterns that put energy near 7,980 Hz. Adaptive Quiet spent extra effort on soft passages. When the diagnostic called for silence, it held the output steady instead of continuing to switch. The recorded level there fell back to the idle level.

Precision II applied a stronger penalty and ran from fast RAM. It did best in the ideal timing model, yet Quiet II and Adaptive Quiet both reduced the measured 8 kHz band more on the Mac XL. Precision II had changed the encoding and the memory location together. We couldn’t tell which change mattered.

**Energy near 8 kHz during Night Flight, compared with P02 Quiet**

| P03 mode | Modeled error | Recorded energy |
| --- | --- | --- |
| Quiet II | −4.41 dB | −8.2 dB |
| Adaptive Quiet | −4.76 dB | −8.3 dB |
| Precision II | −6.92 dB | −6.7 dB |

*Both columns cover 7.5–8.5 kHz. The model measures error against a recalibrated control. The microphone measures the music and noise together. Compare rankings within columns.*

> Adaptive Quiet became the control for a cleaner experiment. We would move the same data and the same code between two kinds of RAM.

[View the P03 recording analysis](figures/p03.png)

## P04 Deep Silence

### A perfect counter, a noisier fade

The ordinary-RAM pass logged 298 large timing corrections, or resyncs. The two accelerated passes logged zero. If we had stopped reading there, we would have kept the wrong reference.

Adaptive Reference replayed the P03 Adaptive Quiet data in ordinary Lisa memory. Adaptive XL moved the same 584-byte playback routine and the same stream into XLerator RAM. Only the third pass, Adaptive XL+, changed the pulse patterns again.

All three sounded reasonably good in the room. The difference became clearest at the end of the chord, as the notes faded and the remaining high-frequency sound stood out. In the narrow band around 8 kHz, the accelerated versions measured 9.2 and 10.3 dB above Reference during the fade.

A resync counted a large delay that the loop detected. Smaller timing changes could still affect the speaker. This comparison showed why the counter was a poor way to choose the best-sounding pass. It did not establish the electrical cause of the extra treble.

**The same fade on three playback paths**

| Mode | Resyncs | A4 | Fade near 8 kHz |
| --- | --- | --- | --- |
| Adaptive Reference | 298 | 439.79 Hz | Baseline |
| Adaptive XL | 0 | 440.00 Hz | +9.2 dB |
| Adaptive XL+ | 0 | 440.01 Hz | +10.3 dB |

*One recording per mode. The band includes the fading music. All three returned to the local noise floor when switching stopped.*

> We retained the ordinary-RAM version for listening comparisons. Its music and diagnostic bytes survived unchanged all the way through P10.

[View the P04 recording analysis](figures/p04.png)

## P05 First Contact

### Two ways to give the Z80 a job

The LisaDAC gave us a second processor. We could send it an arrangement to perform or send it a finished mix, one small piece at a time.

The card software grew out of the Lisa Unbound 04AC work. The 68000 checked the card, saved its memory and installed our Z80 program. Before playing, it timed 16,384 card timer events against the Lisa’s clock. Afterwards it checked completion and restored the card.

The synthesizer fit three voices, a percussion sound, the score, the program and its working space into 2,048 bytes. The host could leave it to play. In the sampled version, the 68000 filled two 256-byte pages. As the Z80 finished one, the host refilled it while the other played. This was pulse-code modulation, or PCM.

Both card tests passed. Both placed the 440 Hz tone within 0.01 Hz of target. Yet the synth sounded metallic. With a 659 Hz test tone the microphone also picked up a conspicuous 1,261 Hz component. We preferred the sampled version of *Night Flight* for its fidelity, despite the extra work it created for the host.

**The first comparison on the card**

| Path | Samples per second | Music | Host work during playback |
| --- | --- | --- | --- |
| Synth | 1,920 | 24 s | No sample refills |
| PCM | 3,840 | 8 s | 238 refills with test |

*Each pass also included eight seconds of diagnostics. The synth used a different arrangement. The closest direct comparison was the opening of the speaker and PCM passes.*

> We kept both engines for one more comparison. The next question was how evenly the samples arrived between those accurate pitch readings.

[View the P05 recording analysis](figures/p05.png)

## P06 Pure Signal

### The case for evenly spaced samples

We lowered the PCM rate from 3,840 to 3,790 samples per second. Two unwanted tones became substantially quieter.

P05’s timer ran at about 22,740 events per second. To average 3,840 samples per second, some samples had to last longer than others. That repeating timing pattern could add faint copies of a note at nearby frequencies.

P06 divided the timer evenly. The synth took twelve ticks per sample, Precision PCM took six and High Resolution PCM took five. The three rates were 1,895, 3,790 and 4,548 samples per second. The PCM passes now played the full 24-second piece and crossed the page-number rollover twice.

The extra components 300 Hz above our reference tones fell sharply. All three passes completed without reported timing errors or underruns. One puzzle survived. On every pass a sweep from 500 to 800 Hz lost level close to 660 Hz. The isolated 659 Hz tone sat about 34–35 dB below the 440 Hz reference despite nearly identical digital levels.

**Two unwanted frequencies in the PCM recordings**

| Mode | 740 Hz during A4 | 959 Hz during E5 |
| --- | --- | --- |
| P05 PCM | −34.5 dB | −32.8 dB |
| P06 Precision PCM | −49.5 dB | −57.9 dB |
| P06 High Resolution PCM | −50.1 dB | −56.3 dB |

*Each recording uses its own 440 Hz tone as 0 dB. P05 to Precision PCM improved by 15.0 and 25.1 dB in these narrow bands. The rate and encoded samples also changed.*

> We kept 4,548 samples per second as the control in P07. Before boosting the missing note, we needed to move the microphone.

[View the P06 recording analysis](figures/p06.png)

## P07 Beyond the Horizon

### The missing note moved

We left the audio bytes, gain and playback rate alone. Then we recorded the Mac XL from the side. The note that nearly vanished from the front came back.

With the recorder in front, we tried 4,548, 5,685 and 7,580 samples per second. *Night Flight* gave us a familiar reference. A second piece, *Beyond the Horizon*, added brighter percussion and chimes. The fastest pass pushed several unwanted copies of high notes much closer to the recorded background.

The dip near 659 Hz persisted. We repeated the fastest mode’s diagnostic from two positions. In the narrow sweep, moving the microphone changed the level at 659 Hz by 13.22 dB. The wider sweep gave almost the same result. Two other dips, near 1.03 and 1.90 kHz, largely disappeared at the side.

The recording included the card, speaker, cabinet, room and microphone. We had strong evidence that listening position mattered. We still couldn’t assign a precise share of the dip to any one component. A boost designed to fill the whole gap at the front could make the same note too prominent elsewhere.

**Response at 659 Hz, relative to 440 Hz in each take**

| Sweep | Front | Side | Change |
| --- | --- | --- | --- |
| 500–800 Hz | −21.99 dB | −8.77 dB | +13.22 dB |
| 160–2,000 Hz | −22.29 dB | −8.48 dB | +13.81 dB |

*Both positions used the same rate of 7,580 samples per second. These readings come from sweeps. The sustained-note comparison was separate.*

> We left the narrow dip alone and kept one microphone position for later mix comparisons. The next sweep would extend to 5 kHz.

[View the P07 recording analysis](figures/p07.png)

## P08 Breaking the Sound Barrier

### A second tone ran downhill

As the test pitch swept upwards, a second tone swept down. For a short stretch, the unwanted tone was louder than the one we had asked for.

We tried 7,580, 9,096 and 11,370 samples per second. The middle setting alternated three timer ticks and two. At a target of 3,500 Hz, the recording contained a 1,048 Hz component 8.86 dB stronger than the target. The two frequencies add to 4,548 Hz, exactly the repetition rate of the two-sample pattern.

The fastest setting used exactly two ticks per sample. Its sweep reached 5 kHz, although a weaker second trace remained near 4.5 kHz. An early build also missed a deadline in a simulated burst of bus activity. We moved some Z80 bookkeeping to mid-page and spaced the host’s writes. All 22 follow-up simulation cases passed. All three final hardware passes completed.

A 16-second excerpt of Nathan Divino’s *Neon* exposed another limit. Even with cleaner treble, the bass lost much of its weight through the Mac XL. For the next tests we chose *Night Flight* and material we could shape instrument by instrument.

**What each sample rate cost the host**

| Samples per second | Timer ticks | Time per 256-byte page |
| --- | --- | --- |
| 7,580 | 3 | 33.77 ms |
| 9,096 | 3 then 2 | 28.14 ms |
| 11,370 | 2 | 22.52 ms |

*The 8.86 dB difference describes one point in the middle-rate sweep. It is not a broadband noise measurement.*

> We fixed the card at 11,370 samples per second, unsigned 8-bit mono and gain 1. From here we could compare mixes on the same playback path.

[View the P08 recording analysis](figures/p08.png)

## P09 Resonance

### How to hear a bass line

The first bass note in *Glass Coast* was close to the room background at 92.5 Hz. Its third harmonic, at 277.5 Hz, gave us a much better place to work.

On the development computer, we prepared three mixes each of *Night Flight* and a new piece, *Glass Coast*. Pure preserved the original mix. Clarity added a broad treble lift and controlled short-term level changes. Resonance kept that treatment, reduced some energy below 143 Hz and added harmonics at two, three, four and five times each bass pitch.

That gave the ear more clues to the pitch without spending so much of the available range on deep bass. In the opening of *Glass Coast*, the third harmonic rose 11.1 dB over Pure. Across both pieces, the combined level of harmonics two through five increased at 42 of 45 measured bass entries.

There was a tradeoff. In *Night Flight*, Clarity gave the snare a stronger attack than Resonance at all 16 measured hits. Some bass notes also jumped out more than others. The speaker treated each set of harmonics differently. Applying the same treatment everywhere left an uneven line.

**Median change from Pure in the recordings**

| Piece | Resonance bass¹ | Clarity snare | Resonance snare |
| --- | --- | --- | --- |
| Night Flight | +9.72 dB | +3.67 dB | +2.58 dB |
| Glass Coast | +6.78 dB | +3.22 dB | +3.03 dB |

*¹ Combined second through fifth harmonics. Snare readings cover the start of each hit in the 2.7–3.9 kHz band. Both measurements include the full mix.*

> We kept Resonance as the next control and used the P09 sweeps to estimate how strongly the Mac XL would reproduce each harmonic.

[View the P09 recording analysis](figures/p09.png)

## P10 Overtones

### Choosing the sound of the flight

The three versions all sounded good. The decision came down to two small details. Could we follow the bass when it changed pitch, and could we hear the front edge of each drum hit?

We paired 16 seconds of *Night Flight* with 36 seconds of *Afterglow*. Its exposed bass opening made it easy to follow individual notes. Resonance was our control. Adaptive used the measured response to rebalance the four harmonics for each bass note. The spread in their combined recorded level fell from 3.8 to 2.5 dB in *Night Flight* and from 4.8 to 3.8 dB in *Afterglow*.

Overtones kept that bass treatment. It added brief harmonics that followed the kick drum’s falling pitch and emphasized the first 72 milliseconds of snare and hi-hat sounds. We did that work before transferring the samples. The Z80 kept running the same playback program used for P08 and P09.

The kick changed least. The clearest result came from the closed hi-hat. In both pieces together, all 71 hi-hat attacks were stronger in the measured band with Overtones than with Adaptive. The overall recorded music levels stayed within 0.5 dB. We chose Overtones for its balance of even bass and clear percussion.

**Overtones compared with Adaptive**

| Attack | Night Flight | Afterglow | Stronger hits |
| --- | --- | --- | --- |
| Kick | +0.72 dB | +0.34 dB | 38 of 49 |
| Snare | +1.70 dB | +1.20 dB | 46 of 48 |
| Closed hi-hat | +1.75 dB | +1.88 dB | 71 of 71 |

*Median change between matched drum hits. Other instruments can overlap those windows. We measured energy in each band and judged the result by ear.*

> The build computer prepared the sound. Could the Mac XL deliver every sample on time while drawing a starship?

[View the P10 recording analysis](data/p10-analysis.png)

![Emulated Overtones results screen showing the P10 playback counters](figures/p10-high.png)

*The emulated P10 player after the Overtones pass. The chart above uses recordings from the physical Mac XL.*

## How close was the preview?

Before transferring P10, we had two ways to preview it. One played the digital output of a model of the card. The other applied a response curve estimated from the sweep recordings of all three P09 passes. We tested the prediction on the opening of *Afterglow*, a piece that hadn’t been part of P09.

Across 14 frequency bands and three versions, the direct preview missed the recording by an average of 4.03 dB. The speaker estimate cut that to 1.26 dB. The most instructive miss was near the old trouble spot. The estimate for the band centered near 630 Hz still sat about 4.9 dB above the recording. A broad band centered at 630 Hz covers the narrow 659 Hz dip as well as neighboring frequencies.

The measurements also kept our expectations in check. On *Afterglow*, the model predicted that Overtones would lift the bass harmonics by a median 4.09 dB over Resonance. The microphone measured 2.82 dB. The preview was useful for narrowing down ideas. We still went back to the Mac XL to choose the mix.

## Back aboard Odyssey XL

An 80-second playback test is an awkward soundtrack. At about 52 seconds the music stops. There are two seconds of deliberate quiet, then the test tones and sweeps begin. We kept that exact sequence for Odyssey because we knew what the last sample and the final checksum should be.

The first combined builds showed why we needed it. Sometimes the sound stopped while the ship kept flying. Audio alone could finish. A full 256-byte page lasted only 22.52 ms. At six frames per second a frame took about 167 ms. Waiting for a frame boundary to service the card would be far too slow.

The renderer checked the clock inside long drawing loops. From P06D26 the host also stopped reading back every sample during playback. It kept page ownership checks and the card’s final checksum. That saved time at the cost of losing the exact location of a bad sample.

P06D27 completed the scripted flight. P06D28 restored autonomous flight, and the same audio program finished again. The Mac XL reported one dropped simulation tick in P06D28. Its audio counters were clean. The scene changes still felt too busy for the calm flight we wanted. Two full runs established a useful result while leaving the earlier stalls and long-term endurance open.

| Build | Frames | Avg. fps | Pages played | Underruns | Checksum |
| --- | --- | --- | --- | --- | --- |
| P06D27 | 478 | 6.0 | 3,554 | 0 | EABD |
| P06D28 | 457 | 5.7 | 3,554 | 0 | EABD |

*The runs used different flight sequences. Both completed 909,824 samples. The frame counts are descriptive, not a controlled speed comparison.*

Overtones was a way to prepare a mix for this particular machine. The bass and percussion decisions were already in the samples before the starship moved. The 68000 and Z80 made sure we heard them all.

## Reading the evidence

### What we heard

The judgments about hiss, metallic tone and preferred mixes come from listening notes. The room measured roughly 26 dB at rest and 46 dB with the Mac XL fans running. Those readings describe the setting. We used the idle sections of each take to estimate its own background.

### What we measured

The acoustic figures describe the speaker, cabinet, room, fans, microphone and recording chain together. The early experiments generally had one take per mode. Treble energy includes musical content. A stronger attack is a band measurement, not a preference test.

### What we simulated

The CPU and card models exercised the playback paths, including injected faults. The P08 deadline miss was simulated. A passing fault test means the code responded as expected. The monochrome player screens are emulated framebuffers.

### What we checked in the files

The 382,050-byte speaker passage and 127,710-byte diagnostic in P03 mode 2 match P04’s reference and the legacy speaker assets in P05–P10. The P10 Overtones master digest matches the 909,824 bytes stored in Odyssey P06D26–D28. The P10 and Odyssey Z80 generator files also match.

### Where to look

The history draws on the README and ENGINEERING notes from all ten builds, the listening sessions, recording charts, measurement tables and two Odyssey result photographs. The P01 notes credit Tom Stepleton’s earlier Lisavox work. The LisaDAC hardware archive credits original designer Daris A. Nevil.

### Project records

The December 15 Lisa Unbound notes and the Test 04AC cold-boot report cover the earlier timeout and follow-up controls. The ten LisaVox XL P01–P10 source and validation archives cover implementation and modeling. The post-run P02–P10 charts cover physical recordings. The P06D27 and P06D28 displays document the flight runs.

[Evidence index and archive checks](SOURCES.md) · [Recalculate selected measurements](data/README.md)

### Earlier work

[Tom Stepleton’s Lisavox](https://codeberg.org/stepleton/lisavox) · [LisaDAC hardware and design history](https://github.com/warmech/lisa-lisadac)

© 2026 Justin Ried · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original text and figures · [Credits and exceptions](../../ATTRIBUTION.md)
