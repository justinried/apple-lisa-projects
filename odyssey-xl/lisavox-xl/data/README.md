# LisaVox XL measurement notes

[Return to the listening study](../README.md) · [View the P10 chart](p10-analysis.png)

The tables come from the project’s Mac XL recording analyses. The program below recomputes the comparisons from those tables. It does not need a Lisa, an emulator or the original audio. It checks the arithmetic at the measurement stage. The recordings would be needed to repeat the earlier signal analysis.

You are welcome to reuse the measurements. The [credit guide](../../../ATTRIBUTION.md#reporting-a-measurement) shows how to cite a sweep. Citation of the data is voluntary. The existing [check.py](check.py) script retains the [Unlicense](../../../LICENSES/Unlicense.txt).

From this directory, run the following command with Python 3.8 or newer. It uses only the standard library.

```sh
python3 check.py
```

| File | Origin and reading guide |
| --- | --- |
| [P07 sweeps](p07-sweeps.csv) | All 2,060 rows from the P07 sweeps table. At 659 Hz subtract the front column from the side column for the same sweep and 7,580 sample rate. |
| [P08 sweeps](p08-sweeps.csv) | All 4,995 rows from the P08 sweeps table. At 3,500 Hz compare the intermediate mode’s mirror and target values, both relative to the calibration tone. Empty cells indicate no value for that pass. |
| [P09 bass](p09-bass.csv) | 45 entries for combined second through fifth harmonic power. The listening guide uses the 11 *Night Flight* rows. The development history also compares all 34 *Glass Coast* entries. Only the song and level columns are retained. |
| [P10 recording measurements](p10-events.csv) | 51 bass entries and 168 percussion measurements from the recording rows of the P10 measurement table. The level columns are relative to A4. The comparison uses the population standard deviation for bass and the median of paired changes for percussion. |
| [P10 preview](p10-preview.csv) | 14 frequency bands for each of the direct preview, speaker estimate and Mac XL recordings. For each preview, average the absolute error over 14 bands × 3 masters. The excerpt covers 0.1–7.9 seconds of *Afterglow*. |
| [P10 chart](p10-analysis.png) | Original summary graphic. The overall music level and pass status come from the session analysis. The script recalculates the band errors, bass spread and attack comparisons. |
| [Odyssey archive checks](odyssey-checks.csv) | File sizes and SHA-256 digests from the archived P06D26, P06D27 and P06D28 sources. |

## Identifying the audio carried into Odyssey

In the P10 source archive, the `high range` entry of `results/mastering.txt` identifies the Overtones PCM. Its SHA-256 is `6afd40d3c36980b925d70ac37c347388985f495123dcbed4bdd23a913ff3acc0`. The P10 Z80 generator `card/agent.py` has SHA-256 `d7ca5489ee185df783634a0d831577a1beccba622ff1356bc207761c60cdb1f8`.

Compare those with the Odyssey files `music/overtones.raw` and `music/agent.py` in the archive checks table. The last column covers the host file `platform/flight_io.inc` across the three Odyssey builds. A matching generator file does not by itself establish identical runtime state on the card.

The short value `EABD` on the CRT is the rolling checksum from playback. It serves a separate purpose from the SHA-256 values used to compare archived files.

## Additional comparisons from the development history

- [P09 snare measurements](p09-snare.csv) contain paired level differences for 16 attacks in *Night Flight* and 18 in *Glass Coast*. The script checks these against the bass comparison. The columns are changes in dB, measured in the 2.7–3.9 kHz band.
- [Speaker asset digests](speaker-checks.csv) record the lengths and SHA-256 values of the music and diagnostic data across P03–P10. The script compares the recorded metadata. The original binaries stay outside this repository.
- [Evidence index](../SOURCES.md) links the original charts and identifies where to find the early tests.
