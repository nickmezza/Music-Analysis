# Music Analysis — 2015 vs. 2025

A personal Python project comparing song duration, structure, and audio
characteristics in two selected top-hits playlists from a decade apart (2015-2025).

## Research Question
- Are tracks in the 2025 sample shorter?
- Do they have shorter intros or reach their first hook sooner?
- Are bridges and fade-outs less common?
- How do tempo, energy, danceability, and other audio characteristics differ?

## Data and scope

Initial resources:
2019 playlist: https://open.spotify.com/playlist/4xYPZBwLtndo3MqjM0kMz1?si=JHBTVO3TStm_jqpOc4avgA
2025 playlist: https://open.spotify.com/playlist/5mCL9f0hUeCm49FFPY8JGn
Organize Your Music: https://organizeyourmusic.playlistmachinery.com/

The datasets were exported using Organize Your Music and supplemented
with song-structure annotations.


The analysis filters each playlist to tracks whose recorded release year
matches the comparison year. This includes 60 tracks from 2015 and
65 tracks from 2025.

These selected playlists provide a sample of music from each year.
Findings describe the tracks included in this sample.

## Analysis

- `analyze_duration.py` compares track durations.
- `analyze_song_structure.py` compares intro length, first-hook timing,
  bridge presence, and fade-outs.
- `analyze_audio_metrics.py` compares BPM, energy, danceability,
  loudness, liveness, valence, acousticness, speechiness, and duration.

## Analysis options

1. Current version: Analyze all 100 tracks in each playlist, including tracks released
outside the playlist's named year.

This compares the complete selected playlists.

2. Optional version: Analyze only tracks whose recorded release year matches the playlist year:

- 2015 playlist — 60 tracks released in 2015
- 2025 playlist — 65 tracks released in 2025

This compares releases from the two selected years within the playlists.

### Switching the duration and song-structure scripts

In `analyze_duration.py` and `analyze_song_structure.py`, place this block
immediately after loading both workbooks and before calculating summaries
to use matching release years:

```python
songs_2015["year"] = pd.to_numeric(songs_2015["year"], errors="raise")
songs_2025["year"] = pd.to_numeric(songs_2025["year"], errors="raise")

songs_2015 = songs_2015.loc[songs_2015["year"] == 2015].copy()
songs_2025 = songs_2025.loc[songs_2025["year"] == 2025].copy()

print(f"2015 releases included: {len(songs_2015)}")
print(f"2025 releases included: {len(songs_2025)}")
```

Remove or comment out this block to use the full playlists.

### Switching the audio-metrics script

In `analyze_audio_metrics.py`, filtering happens inside `load_playlist()`.

Keep this line to use matching release years:

```python
songs = songs.loc[songs["year"] == release_year].copy()
```

Comment it out to use the full playlists:

```python
# songs = songs.loc[songs["year"] == release_year].copy()
```

### Retaining both analyses

Running the scripts again overwrites their existing output files.
To keep both comparisons, rename the generated charts and CSVs before
rerunning, using suffixes such as `_full_playlist` and `_matching_year`.

## Preliminary findings - matching release years

These results use all 100 tracks in each playlist, including songs released
outside the playlist’s named year. Each metric uses its available nonblank
observations.

- **Song duration:** Median duration decreased from 216 seconds in the 2015
  playlist to 186.5 seconds in the 2025 playlist, a reduction of 29.5 seconds.
- **Intro length:** Median intro length increased from 9 to 11 seconds.
  This comparison includes 99 annotated tracks from 2015 and 98 from 2025.
- **First-hook timing:** The median first hook occurred at 32 seconds in
  2015 and 32.5 seconds in 2025. This includes 98 annotated tracks from
  2015 and 96 from 2025.
- **Bridges:** Bridge prevalence increased from 63% to 65%, a difference
  of 2 percentage points. All 100 tracks in each playlist were annotated.
- **Fade-outs:** Fade-outs appeared in 6.1% of coded 2015 tracks and 0% of
  coded 2025 tracks. This finding remains preliminary, with 82 tracks
  coded for 2015 and 77 for 2025.

These findings describe the selected playlists and depend on the accuracy
of the recorded annotations.

## Limitations and work in progress

Some annotations remain missing or require verification. Each metric
uses the available observations, with counts reported in
`song_structure_counts.csv`.

Differences may reflect playlist selection, genre composition, and
annotation decisions. The results do not establish the causes of changes.

## Running the project

Keep the three Python scripts and these workbooks in the same folder:

- `spotify_2015_annotated.xlsx`
- `spotify_2025_annotated.xlsx`

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the scripts:

```bash
python analyze_duration.py
python analyze_song_structure.py
python analyze_audio_metrics.py
```

Close each chart window to allow its script to finish.

## Charts

The images below reflect the analysis mode used when they were generated.

![Duration comparison](duration_comparison.png)

![Song structure comparison](song_structure_comparison.png)

![Audio metrics comparison](audio_metrics_comparison.png)
