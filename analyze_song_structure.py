from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

project_folder = Path(__file__).resolve().parent

annotation_columns = [
    "intro_sec",
    "first_hook_sec",
    "bridge_present",
    "fade_out",
]


def load_playlist(filename):
    songs = pd.read_excel(project_folder / filename)

    # The 2025 workbook uses "first_hook".
    songs = songs.rename(columns={
        "dur": "duration_sec",
        "first_hook": "first_hook_sec",
    })

    required_columns = [
        "title",
        "artist",
        "duration_sec",
        *annotation_columns,
    ]

    missing_columns = [
        column for column in required_columns
        if column not in songs.columns
    ]

    if missing_columns:
        raise ValueError(
            f"{filename}: missing columns {missing_columns}"
        )

    for column in ["duration_sec", *annotation_columns]:
        songs[column] = pd.to_numeric(
            songs[column], errors="raise"
        )

    for column in ["bridge_present", "fade_out"]:
        values = songs[column].dropna()

        if not values.isin([0, 1]).all():
            raise ValueError(
                f"{filename}: {column} must contain 0, 1, or blanks."
            )

    for column in ["intro_sec", "first_hook_sec"]:
        invalid = (
            (songs[column] < 0)
            | (songs[column] > songs["duration_sec"])
        )

        if invalid.any():
            raise ValueError(
                f"{filename}: check {column} for "
                f"{songs.loc[invalid, 'title'].tolist()}"
            )

    return songs


def summarize_structure(songs):
    return pd.Series({
        "Median intro (seconds)": songs["intro_sec"].median(),
        "Median first hook (seconds)": songs["first_hook_sec"].median(),
        "Bridge present (%)": songs["bridge_present"].mean() * 100,
        "Fade-out present (%)": songs["fade_out"].mean() * 100,
    })


songs_2015 = load_playlist("spotify_2015_annotated.xlsx")
songs_2025 = load_playlist("spotify_2025_annotated.xlsx")



print(f"2015 releases included: {len(songs_2015)}")
print(f"2025 releases included: {len(songs_2025)}")


summary = pd.DataFrame({
    "2015": summarize_structure(songs_2015),
    "2025": summarize_structure(songs_2025),
})

summary["Change: 2025 minus 2015"] = summary["2025"] - summary["2015"]

counts = pd.DataFrame({
    "2015": songs_2015[annotation_columns].count(),
    "2025": songs_2025[annotation_columns].count(),
})
counts.index.name = "Metric"

print("\nSONG STRUCTURE COMPARISON")
print(summary.round(2).to_string())

print("\nNUMBER OF TRACKS ANNOTATED")
print(counts.to_string())

summary.to_csv(project_folder / "song_structure_summary.csv")
counts.to_csv(project_folder / "song_structure_counts.csv")

# Save a review list for each playlist.
for year, songs in [(2015, songs_2015), (2025, songs_2025)]:
    missing = songs[annotation_columns].isna().any(axis=1)

    songs.loc[
        missing,
        ["title", "artist", *annotation_columns],
    ].to_csv(
        project_folder / f"annotations_to_review_{year}.csv",
        index=False,
    )

# Show the four metrics with their own scales.
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

chart_details = [
    ("Median intro (seconds)", "Median Intro Length", "Seconds", "intro_sec"),
    (
        "Median first hook (seconds)",
        "Median Time to First Hook",
        "Seconds",
        "first_hook_sec",
    ),
    ("Bridge present (%)", "Tracks with a Bridge", "Percent", "bridge_present"),
    ("Fade-out present (%)", "Tracks with a Fade-Out", "Percent", "fade_out"),
]

for ax, (metric, title, unit, column) in zip(
    axes.flat, chart_details
):
    values = summary.loc[metric, ["2015", "2025"]].to_numpy(dtype=float)
    sample_counts = counts.loc[column, ["2015", "2025"]]

    ax.bar(["2015", "2025"], values, color=["#4472C4", "#ED7D31"])
    ax.set(
        title=title,
        xlabel="Playlist year",
        ylabel=unit,
    )

    if unit == "Percent":
        ax.set_ylim(0, 110)
    else:
        ax.set_ylim(0, max(1, pd.Series(values).max() * 1.25))

    for position, (value, count) in enumerate(
        zip(values, sample_counts)
    ):
        if pd.notna(value):
            label = f"{value:.1f}"
            if unit == "Percent":
                label += "%"

            ax.annotate(
                f"{label}\nn={int(count)}",
                xy=(position, value),
                xytext=(0, 5),
                textcoords="offset points",
                ha="center",
                va="bottom",
            )

fig.suptitle("Song Structure — 2015 and 2025 Playlists")
fig.tight_layout()
fig.savefig(project_folder / "song_structure_comparison.png", dpi=200)
plt.show()



audio_metrics = {
    "bpm": "Tempo (BPM)",
    "dnce": "Danceability",
    "nrgy": "Energy",
    "dB": "Loudness (dB)",
    "val": "Valence",
    "acous": "Acousticness",
    "spch": "Speechiness",
}

audio_results = []

for column, label in audio_metrics.items():
    values_2015 = pd.to_numeric(songs_2015[column], errors="raise")
    values_2025 = pd.to_numeric(songs_2025[column], errors="raise")

    audio_results.append({
        "Metric": label,
        "2015 count": values_2015.count(),
        "2025 count": values_2025.count(),
        "2015 mean": values_2015.mean(),
        "2025 mean": values_2025.mean(),
        "2015 median": values_2015.median(),
        "2025 median": values_2025.median(),
        "Median change": values_2025.median() - values_2015.median(),
    })

audio_summary = pd.DataFrame(audio_results).set_index("Metric")

print("\nAUDIO METRIC COMPARISON")
print(audio_summary.round(2).to_string())

audio_summary.to_csv(project_folder / "audio_metrics_summary.csv")


