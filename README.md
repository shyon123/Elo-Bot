# Elo Bot

Computes Elo ratings from a list of head-to-head results. Load matches from a CSV or scan a photo of a
results sheet (OCR with Tesseract), edit them in the browser, and get a leaderboard.

## Match format

One match per line: `player1, player2, result`

| result | meaning |
| --- | --- |
| `1` | player 1 wins |
| `2` | player 2 wins |
| `0` | draw |

Headers and malformed lines are skipped. Everyone starts at 1000; K = 32.
See [`backend/input_file.txt`](backend/input_file.txt) for an example.

## Setup

Requires Python 3.9+. For image scanning, also install [Tesseract](https://tesseract-ocr.github.io/tessdoc/Installation.html)
(`brew install tesseract`, `sudo apt install tesseract-ocr`, or the Windows installer). If it isn't on your PATH,
set `TESSERACT_CMD` to its full path.

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run the web app

```bash
uvicorn api:app --reload
```

Open http://127.0.0.1:8000.

API endpoints: `POST /compute` (CSV upload → leaderboard), `POST /parse-image` (image → matches),
`GET /leaderboard`. Interactive docs are at `/docs`.

## Command line

```bash
python main.py matches.csv
```

Ratings are stored in `backend/elo.db` (SQLite, git-ignored). Each compute starts from a fresh table.
