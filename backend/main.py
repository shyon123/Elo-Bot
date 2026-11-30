"""Command-line version: python main.py [matches.csv]"""
import sys

import file_processor
import reset
import search


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input_file.txt"
    reset.reset_db()
    file_processor.ingest_file(path)
    for i, p in enumerate(search.show_top_players(), 1):
        print(f"{i:>3}. {p['name']:<20} {p['rating']:.0f}")


if __name__ == "__main__":
    main()
