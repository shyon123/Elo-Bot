import io
import os
import shutil

import pytesseract
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, UnidentifiedImageError

from elo_calc import process_match
from file_processor import parse_rows
from my_database import init_db
from reset import reset_db
from search import show_top_players

# Point pytesseract at Tesseract if it isn't on PATH, e.g.
# TESSERACT_CMD="C:\Program Files\Tesseract-OCR\tesseract.exe"
if os.getenv("TESSERACT_CMD"):
    pytesseract.pytesseract.tesseract_cmd = os.environ["TESSERACT_CMD"]

STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")

app = FastAPI(title="Elo Bot")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()


@app.get("/")
def index():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


@app.get("/leaderboard")
def leaderboard():
    return {"leaderboard": show_top_players()}


@app.post("/compute")
async def compute(file: UploadFile = File(...)):
    contents = await file.read()
    try:
        lines = contents.decode("utf-8-sig").splitlines()
    except UnicodeDecodeError:
        raise HTTPException(400, "File must be UTF-8 text/CSV.")

    reset_db()
    count = 0
    for p1, p2, res in parse_rows(lines):
        process_match(p1, p2, res)
        count += 1

    return {"matches_processed": count, "leaderboard": show_top_players()}


@app.post("/parse-image")
async def parse_image(file: UploadFile = File(...)):
    if not shutil.which(pytesseract.pytesseract.tesseract_cmd):
        raise HTTPException(500, "Tesseract OCR is not installed (see README).")
    contents = await file.read()
    try:
        image = Image.open(io.BytesIO(contents))
    except UnidentifiedImageError:
        raise HTTPException(400, "Could not read that image.")
    raw_text = pytesseract.image_to_string(image)

    matches = [
        {"player1": p1, "player2": p2, "result": str(res)}
        for p1, p2, res in parse_rows(raw_text.splitlines())
    ]
    return {"matches": matches, "raw_text": raw_text}


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
