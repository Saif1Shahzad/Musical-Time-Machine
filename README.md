# Musical Time Machine

A small utility to time-travel through music charts for a given date. It fetches the songs page (e.g., a Billboard-like chart), parses the titles and artists, and prepares data for building a nostalgic playlist.

## Project Status

- In Progress: actively building and refining features.

## What’s Next: Spotify Integration

Planned module to search parsed songs on Spotify and add them to a custom playlist:

- Authenticate via Spotify Web API (user auth).
- Search each parsed song (title + artist) on Spotify.
- Create a user playlist (or use an existing one).
- Add the matched tracks to the playlist.

Notes:

- You’ll need a Spotify Developer app (Client ID/Secret) and redirect URI.
- Library option: Spotipy or direct Web API calls via `requests`.

## Current Scripts

- `request_songs_html.py`: Retrieves the songs chart HTML for a specific date and saves it locally.
- `beautiful_soup_songs_parser.py`: Parses saved HTML (e.g., `songs_2004-02-09.html`) to extract song titles and artists.

## Setup

1. Python 3.10+ recommended.
2. Install dependencies:
   - `pip install requests beautifulsoup4`
   - (Planned) `pip install spotipy` for Spotify integration

## Usage

- Fetch chart HTML for your target date (example):
  - `python request_songs_html.py`
- Parse a saved HTML file to extract songs:
  - `python beautiful_soup_songs_parser.py`

## Roadmap

- [x] Fetch chart HTML for a date
- [x] Parse titles and artists from saved HTML
- [ ] Spotify auth & token handling
- [ ] Search tracks on Spotify
- [ ] Create playlist and add tracks
- [ ] Add basic retry/error handling and logging

## Notes

- Example input file: `songs_2004-02-09.html` (for local parsing/dev).
- The Spotify module will be added next and wired into the parsed output.
