"""Recompute the published recording comparisons. Requires Python 3.8+."""
import csv
from pathlib import Path
from statistics import mean, median, pstdev


def rows(name):
    with Path(__file__).with_name(name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def values(records, key):
    return [float(row[key]) for row in records]


for row in rows("p07-sweeps.csv"):
    if row["Frequency_Hz"] == "659":
        delta = float(row["P07_Test_Side_7580_dB_vs_440Hz"]) - float(
            row["P07_Test_Front_7580_dB_vs_440Hz"]
        )
        print("P07", row["Sweep"], "side minus front at 659 Hz", f"{delta:+.2f} dB")

for row in rows("p08-sweeps.csv"):
    if row["Target_Hz"] == "3500":
        delta = float(row["P08_Intermediate_mirror_dB_vs_440Hz"]) - float(
            row["P08_Intermediate_9096_dB_vs_440Hz"]
        )
        print("P08", row["P08_Intermediate_mirror_Hz"], "Hz minus 3500 Hz", f"{delta:+.2f} dB")

bass = [r for r in rows("p09-bass.csv") if r["Song"] == "Night Flight"]
delta = values(bass, "Resonance_minus_Clarity_dB")
print("P09 Night Flight", sum(x > 0 for x in delta), "of", len(delta),
      "higher, median", f"{median(delta):+.2f} dB")

events = rows("p10-events.csv")
songs = ["Night Flight", "Afterglow"]
for song in songs:
    bass = [r for r in events if r["Section"] == song and r["Event"] == "Bass root"]
    print("P10", song, len(bass), "entries, spread in dB for Resonance and Adaptive",
          *(f"{pstdev(values(bass, m)):.1f}" for m in ["Resonance", "Adaptive"]))

for instrument in ["Kick", "Snare", "Closed hat"]:
    hits = [r for r in events if r["Event"] == instrument]
    diffs = values(hits, "Overtones_minus_Adaptive")
    print(instrument, sum(x > 0 for x in diffs), "of", len(hits), "higher")
    for song in songs:
        subset = [r for r in hits if r["Section"] == song]
        print(" ", song, f"{median(values(subset, 'Overtones_minus_Adaptive')):+.2f} dB")

data = {(r["Source"], float(r["Frequency_Hz"]), m): float(r[m])
        for r in rows("p10-preview.csv") for m in ["Resonance", "Adaptive", "Overtones"]}
for source in ["Digital WAV", "Speaker WAV"]:
    delta = {(hz, m): level - data["Recordings", hz, m]
             for (s, hz, m), level in data.items() if s == source}
    print(source, len(delta), "comparisons, mean absolute error",
          f"{mean(map(abs, delta.values())):.2f} dB")
    print("  630 Hz mean signed error",
          f"{mean(d for (hz, _), d in delta.items() if 630 <= hz < 631):+.1f} dB")

print("P09 changes relative to Pure")
for filename in ["p09-bass.csv", "p09-snare.csv"]:
    for song in ["Night Flight", "Glass Coast"]:
        subset = [r for r in rows(filename) if r["Song"] == song]
        print(filename, song, "entries", len(subset))
        for mode in ["Clarity", "Resonance"]:
            change = values(subset, mode + "_minus_Pure_dB")
            print(" ", mode, f"{median(change):+.2f} dB", sum(x > 0 for x in change), "higher")
        print("  Resonance below Clarity", sum(x < 0 for x in values(subset, "Resonance_minus_Clarity_dB")))
digests = rows("speaker-checks.csv")
same = len({(r["Music_SHA256"], r["Diagnostic_SHA256"]) for r in digests}) == 1
print("P03 to P10 speaker data, matching recorded digests", same)
