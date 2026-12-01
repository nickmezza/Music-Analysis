import matplotlib.pyplot as plt

from pathlib import Path

import pandas as pd

project_folder = Path(__file__).resolve().parent

audio_metrics = {
    "bpm": "Tempo (BPM)",
    "nrgy": "Energy",
    "dnce": "Danceability",
    "dB": "Loudness (dB)",
    "live": "Liveness",
    "val": "Valence",
    "acous": "Acousticness",
    "spch": "Speechiness",
    "dur": "Duration (seconds)",
}


def load_playlist(filename, release_year):
    songs = pd.read_excel(project_folder / filename)

    songs["year"] = pd.to_numeric(songs["year"], errors="raise")
    songs = songs.loc[songs["year"] == release_year].copy()

    for column in audio_metrics:
        songs[column] = pd.to_numeric(songs[column], errors="raise")

    return songs


songs_2015 = load_playlist("spotify_2015_annotated.xlsx", 2015)
songs_2025 = load_playlist("spotify_2025_annotated.xlsx", 2025)

print(f"2015 releases included: {len(songs_2015)}")
print(f"2025 releases included: {len(songs_2025)}")

audio_results = []

for column, label in audio_metrics.items():
    values_2015 = songs_2015[column]
    values_2025 = songs_2025[column]

    audio_results.append({
        "Metric": label,
        "2015 count": values_2015.count(),
        "2025 count": values_2025.count(),
        "2015 mean": values_2015.mean(),
        "2025 mean": values_2025.mean(),
        "Mean change": values_2025.mean() - values_2015.mean(),
        "2015 median": values_2015.median(),
        "2025 median": values_2025.median(),
        "Median change": values_2025.median() - values_2015.median(),
    })

audio_summary = pd.DataFrame(audio_results).set_index("Metric")

print("\nAUDIO METRIC COMPARISON")
print(audio_summary.round(2).to_string())

output_file = project_folder / "audio_metrics_summary.csv"
audio_summary.to_csv(output_file)

print(f"\nResults saved to: {output_file}")



fig, axes = plt.subplots(3, 3, figsize=(14, 12))

for ax, (column, label) in zip(axes.flat, audio_metrics.items()):
    ax.boxplot([
        songs_2015[column].dropna(),
        songs_2025[column].dropna(),
    ])

    ax.set_xticks([1, 2], ["2015", "2025"])
    ax.set_title(label)
    ax.set_xlabel("Release year")
    ax.set_ylabel(label)
    ax.grid(axis="y", alpha=0.3)

fig.suptitle(
    "Audio Characteristics of Selected 2015 and 2025 Releases",
    fontsize=16,
)

fig.tight_layout(rect=[0, 0, 1, 0.95])

chart_file = project_folder / "audio_metrics_comparison.png"
fig.savefig(chart_file, dpi=200)

print(f"Chart saved to: {chart_file}")

plt.show()