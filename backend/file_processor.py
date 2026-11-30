import csv

import my_database as db
from elo_calc import SCORES, process_match


def parse_rows(lines):
    """Yield (player1, player2, result) from CSV lines, skipping headers and malformed rows."""
    for row in csv.reader(lines):
        if len(row) != 3:
            continue
        p1, p2, res = (x.strip() for x in row)
        if not p1 or not p2 or not res.isdigit() or int(res) not in SCORES:
            continue
        yield p1, p2, int(res)


def ingest_file(file_path, db_file=db.DEFAULT_DB):
    db.init_db(db_file)
    with open(file_path, newline="") as f:
        for p1, p2, res in parse_rows(f):
            process_match(p1, p2, res, db_file=db_file)
