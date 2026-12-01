from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

project_folder = Path(__file__).resolve().parent


def load_playlist(filename):
    songs = pd.read_excel(project_folder / filename)
    songs = songs.rename(columns={"dur": "duration_sec"})
    songs["duration_sec"] = pd.to_numeric(
        songs["duration_sec"], errors="raise"
    )

    if songs["duration_sec"].dropna().le(0).any():
        raise ValueError(f"{filename}: durations must be positive.")

    return songs


songs_2015 = load_playlist("spotify_2015_annotated.xlsx")
songs_2025 = load_playlist("spotify_2025_annotated.xlsx")



print(f"2015 releases included: {len(songs_2015)}")
print(f"2025 releases included: {len(songs_2025)}")

summary = pd.DataFrame({
    "2015": songs_2015["duration_sec"].agg(
        ["count", "mean", "median", "std", "min", "max"]
    ),
    "2025": songs_2025["duration_sec"].agg(
        ["count", "mean", "median", "std", "min", "max"]
    ),
})

summary.index = [
    "Tracks measured",
    "Mean duration (seconds)",
    "Median duration (seconds)",
    "Standard deviation (seconds)",
    "Minimum duration (seconds)",
    "Maximum duration (seconds)",
]

summary["Change: 2025 minus 2015"] = summary["2025"] - summary["2015"]

print("\nDURATION COMPARISON")
print(summary.round(2).to_string())

summary.to_csv(project_folder / "duration_summary.csv")

fig, ax = plt.subplots(figsize=(7, 5))

ax.boxplot([
    songs_2015["duration_sec"].dropna(),
    songs_2025["duration_sec"].dropna(),
])

ax.set_xticks([1, 2], ["2015", "2025"])
ax.set(
    title="Track Duration by Playlist Year",
    xlabel="Playlist year",
    ylabel="Duration (seconds)",
)

fig.tight_layout()
fig.savefig(project_folder / "duration_comparison.png", dpi=200)
plt.show()

