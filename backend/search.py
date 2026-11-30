import my_database as db


def show_top_players(db_file=db.DEFAULT_DB, n=100):
    with db.get_connection(db_file) as conn:
        c = conn.cursor()
        c.execute("SELECT name, rating FROM Players ORDER BY rating DESC LIMIT ?", (int(n),))
        rows = c.fetchall()
    return [{"name": name, "rating": rating} for name, rating in rows]


def search_player(name, db_file=db.DEFAULT_DB):
    with db.get_connection(db_file) as conn:
        c = conn.cursor()
        c.execute("SELECT rating FROM Players WHERE name=?", (name,))
        result = c.fetchone()
        if not result:
            print("Player not found.")
            return
        print(f"{name}: Elo {round(result[0])}")

        c.execute("SELECT * FROM Matches WHERE player1=? OR player2=? ORDER BY timestamp DESC", (name, name))
        for m in c.fetchall():
            print(f"vs {m[2] if m[1] == name else m[1]} | Result: {m[3]} | Time: {m[4]}")
