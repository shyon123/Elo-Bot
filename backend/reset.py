import my_database as db


def reset_db(db_file=db.DEFAULT_DB):
    db.init_db(db_file)
    with db.get_connection(db_file) as conn:
        c = conn.cursor()
        c.execute("DELETE FROM Matches")
        c.execute("DELETE FROM Players")
        conn.commit()
    print(f"{db_file} has been reset.")


if __name__ == "__main__":
    reset_db()
