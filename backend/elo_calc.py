import my_database as db

# result: 0 = draw, 1 = player1 wins, 2 = player2 wins
SCORES = {0: 0.5, 1: 1.0, 2: 0.0}


def update_elo(r1, r2, result, k=32):
    expected1 = 1 / (1 + 10 ** ((r2 - r1) / 400))
    score1 = SCORES[result]
    score2 = 1.0 - score1
    r1_new = r1 + k * (score1 - expected1)
    r2_new = r2 + k * (score2 - (1 - expected1))
    return round(r1_new, 2), round(r2_new, 2)


def process_match(player1, player2, result, db_file=db.DEFAULT_DB):
    result = int(result)
    if result not in SCORES:
        raise ValueError(f"result must be 0, 1 or 2, got {result}")

    with db.get_connection(db_file) as conn:
        c = conn.cursor()

        for player in (player1, player2):
            c.execute("INSERT OR IGNORE INTO Players (name, rating) VALUES (?, ?)", (player, 1000))

        c.execute("SELECT rating FROM Players WHERE name=?", (player1,))
        r1 = c.fetchone()[0]
        c.execute("SELECT rating FROM Players WHERE name=?", (player2,))
        r2 = c.fetchone()[0]

        new_r1, new_r2 = update_elo(r1, r2, result)

        c.execute("UPDATE Players SET rating=? WHERE name=?", (new_r1, player1))
        c.execute("UPDATE Players SET rating=? WHERE name=?", (new_r2, player2))
        c.execute("INSERT INTO Matches (player1, player2, result) VALUES (?, ?, ?)",
                  (player1, player2, result))
        conn.commit()
