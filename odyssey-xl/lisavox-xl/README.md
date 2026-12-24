# LisaVox XL · How we tuned the LisaDAC for Odyssey XL

[Read the illustrated history (PDF)](LisaVox_XL_Development_History.pdf)

*Odyssey XL audio research · Macintosh XL · LisaDAC 1.1, slot 3*

[Read the P01–P10 development history](HISTORY.md) · [Browse the evidence](SOURCES.md)

We sent 440 Hz and 659 Hz to the LisaDAC at the same digital level. On the recording, the second tone all but disappeared. Was the card losing a note?

We played a sweep with the recorder in front of the Mac XL, then repeated it from the side. At 659 Hz the level rose **13.22 dB** just by changing where we listened. A filter that tried to undo the whole dip from the front would have overcorrected it at the side.

That experiment changed how we approached the soundtrack. We measured what came out of the machine, kept the parts of the response we could reproduce, and shaped the music before the 68000 ever saw it.

## Why Odyssey needed a separate player

In Odyssey XL, a dropout could come from the card, the audio stream or the time spent drawing a frame. LisaVox XL took flight rendering out of the experiment. We could play a familiar passage, change one part of the audio path, record the Mac XL and check the card’s report before putting the result back into flight.

The test machine was a square-pixel Macintosh XL with a 16 MHz XLerator, 16 MiB of fast RAM and 2 MiB of Lisa RAM. The tests ran directly from BLU. The recordings include the speaker, cabinet, fans, room and microphone. The measured response describes that entire path.

| Builds | Question | What carried forward |
| --- | --- | --- |
| P01–P04 | Could we reduce hiss and check pitch on the built-in speaker? | A repeatable passage from *Night Flight*, a speaker reference and quiet intervals for measuring noise. |
| P05 · First Contact | What work could the LisaDAC do on its own? | A self-contained Z80 synthesizer and a separate path for streamed samples. |
| P06–P08 | How fast and how evenly should samples arrive? | A regular two-tick cadence, 11,370 samples per second, 8-bit mono and card gain 1. |
| P09 · Resonance | Could we make low notes easier to follow? | Extra harmonics related to the pitch of each bass note. |
| P10 · Overtones | Could the bass stay even as the notes changed, while the drums stood out? | A measured response model, note-by-note shaping and a short emphasis at the start of drum hits. |

## Two ways to use the card

The P05 synthesizer fit its program, score, waves, envelopes, mailbox and stack into **2,048 bytes**. Once started, the card’s Z80 could play three voices and a short percussion sound without a steady stream of data from the 68000. That remains an interesting option for software with a very busy host processor.

The other approach was pulse-code modulation (PCM). A build computer prepared the complete mix, then the 68000 supplied a stream of sample values to the card. This let us change the sound of individual instruments without adding a real-time mixer to the flight code. It also gave Odyssey a continuing obligation to refill the card while drawing.

## Choosing a sample rate

The card program serviced its timer about 22,740 times per second. P06 used whole numbers of timer ticks per sample. P07 pushed the fastest rate from 4,548 to 7,580 samples per second. P08 carried that setting forward as a control and tried two more.

| P08 rate | Ticks per sample | Time to play 256 samples |
| ---: | --- | ---: |
| 7,580 | 3 | 33.77 ms |
| 9,096 | Alternating 3 and 2 | 28.14 ms |
| 11,370 | 2 | 22.52 ms |

The middle rate illustrates why an average can be misleading. Alternating long and short holds creates extra tones. With a 3,500 Hz target in the P08 sweep, the recording measured an unwanted component at 1,048 Hz about **8.9 dB stronger** than the target itself. That is a particularly conspicuous point in the sweep, not an average over the full recording.

The fastest tested setting gave us evenly spaced samples and enough bandwidth to run the diagnostic sweep up to 5 kHz. We kept that rate fixed for P09 and P10. It gave the host the shortest refill window in the table.

## What the microphone taught us

Here is the P07 comparison at 7,580 samples per second. All entries are relative to the 440 Hz reference in the same run.

| Sweep through 659 Hz | Front | Side | Change |
| --- | ---: | ---: | ---: |
| 500–800 Hz, linear | −21.99 dB | −8.77 dB | +13.22 dB |
| 160–2,000 Hz, logarithmic | −22.29 dB | −8.48 dB | +13.81 dB |

Both sweeps told the same story. We left the narrow dip alone. For normal comparisons we kept the microphone position, orientation, gain and fans consistent, and we used the same diagnostic samples across the three masters.

We also built a preview from the P09 sweeps. On the opening of *Afterglow*, the average absolute difference from the P10 recordings fell from **4.03 dB** for the direct digital preview to **1.26 dB** for the speaker estimate. That comparison covers 14 frequency bands from 200 Hz to 4 kHz across three masters. The estimate still missed the 630 Hz band by about 4.9 dB. It helped us choose what to try on the machine.

## Helping bass notes survive the speaker

P09 gave us three versions of the same material. Pure established a baseline. Clarity applied a broad treble lift and gentle control of local levels. Resonance reduced some energy below 143 Hz and added the second through fifth harmonics of each bass note.

For a low note near 73 Hz, that placed related energy near 147, 220, 294 and 367 Hz. Those frequencies give the ear more clues to the note’s pitch. Raising everything in the bass would have spent some of the available 8-bit range on frequencies the recording barely captured.

In *Night Flight*, Resonance increased the combined energy of those harmonics over Clarity at all 11 measured bass entries. The median increase was 9.87 dB. The next question was whether some notes now stood out too much.

### Adaptive adjusted the balance note by note

P10 used the measured response to weight the harmonics separately for each bass pitch. The build computer did this once, before playback. The player did no live microphone analysis.

| Recording | Bass entries | Variation with Resonance | Variation with Adaptive |
| --- | ---: | ---: | ---: |
| *Night Flight* | 8 | 3.8 dB | 2.5 dB |
| *Afterglow* | 43 | 4.8 dB | 3.8 dB |

Variation is the standard deviation of the combined level of harmonics two through five at the measured entries. P10 used a shorter excerpt of *Night Flight* than P09. Compare the modes within each experiment.

### Overtones brought the drums forward

Overtones kept the Adaptive bass treatment. It added harmonics that followed the kick’s falling pitch and emphasized the first 72 milliseconds of the snare and closed hi-hat. Across both songs, the three recorded versions were within 0.5 dB of one another in overall music level.

| Drum | Median change in *Night Flight* | Median change in *Afterglow* | Stronger attacks across both |
| --- | ---: | ---: | ---: |
| Kick | +0.72 dB | +0.34 dB | 38 of 49 |
| Snare | +1.70 dB | +1.20 dB | 46 of 48 |
| Closed hi-hat | +1.75 dB | +1.88 dB | 71 of 71 |

These are changes from Adaptive to Overtones in the recorded mix. The kick measurement covers 175–430 Hz, the snare and hat measurements 2.7–3.9 kHz. Other instruments can overlap those windows. The most consistent change was at the start of the hi-hat hits. The kick changed much less. All three versions sounded good in the listening session, so the measurements are useful for choosing a treatment without declaring an overall winner.

## What went back into Odyssey

The P10 Overtones program contains 16 seconds of *Night Flight*, 36 seconds of *Afterglow* and 28 seconds of diagnostics, plus page padding. The two seconds of quiet after the music are deliberate. The complete program takes 3,554 pages.

We compared P10’s mastering record with the PCM in Odyssey builds P06D26, P06D27 and P06D28. All three contain **the same 909,824-byte Overtones program**. The Z80 generator also matches across the four archives. The host code evolved in a significant way. LisaVox verified every sample immediately after writing it. From P06D26, Odyssey verified each page handoff and checked the final playback checksum without reading every sample back.

The next test was to keep those pages arriving during a flight. In P06D27 the Mac XL played the entire program while rendering 478 frames, with zero reported underruns. The [Odyssey XL playback study](../Odyssey_XL_LisaDAC.md) follows that work inside the renderer.

## How to repeat the comparison on another machine

1. Record a familiar passage and a diagnostic sequence with the same gain, listening position and fan settings. Include a quiet interval with the DAC enabled. Note the card revision, slot, speaker path and recorder settings.
2. Check the card’s completion status, sample count, checksum, timing and underruns before comparing sound quality. Keep a photograph of the report with each recording.
3. Use the 440 Hz reference in each recording. If one frequency looks especially weak, repeat the sweep with the microphone in a second position before designing a filter.
4. Hold the timer setting, gain, samples used for diagnostics and overall music level steady while comparing different mixes. Listen for bass notes that disappear and for percussion that becomes harsh.
5. Run the preferred mix again with graphics enabled. A good audio-only result leaves the refill timing under load untested.

[The P10 comparison chart](data/p10-analysis.png) and [measurement files and calculations](data/README.md) accompany this study. The card’s [hardware archive](https://github.com/warmech/lisa-lisadac) covers its MacWorks history and credits original designer Daris A. Nevil.

[Project credits and reuse](../../ATTRIBUTION.md) · [License guide](../../LICENSE)
