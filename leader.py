# MEMBER 4: Leaderboard and file handling
# Concepts: csv module, reading and writing files, sorting with a lambda.

import csv
import os
from datetime import datetime

FILE = "scores.csv"
FIELDS = ["name", "topic", "score", "total", "seconds", "date"]


def save_score(name, topic, score, total, seconds):
    """Append one result to the CSV file."""
    new_file = not os.path.exists(FILE)
    with open(FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()    # header only the first time
        writer.writerow({
            "name": name, "topic": topic, "score": score, "total": total,
            "seconds": seconds, "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        })


def load_scores(limit=10):
    """Read all results, best first (higher score, then faster time)."""
    if not os.path.exists(FILE):
        return []
    with open(FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["score"] = int(row["score"])
        row["seconds"] = int(row["seconds"])
    rows.sort(key=lambda r: (-r["score"], r["seconds"]))
    return rows[:limit]
  
