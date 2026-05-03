import json
import heapq
import os
from datetime import datetime


class Leaderboard:
    def __init__(self, file_path="game/leaderboard_data.json"):
        self.file_path = file_path
        self.heap = []
        self.load()

    def load(self):
        """Load leaderboard data from file into heap."""
        self.heap = []

        if not os.path.exists(self.file_path):
            return

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            for entry in data:
                heapq.heappush(
                    self.heap,
                    (
                        -entry["score"],   # max-score behavior using min-heap
                        entry["timestamp"],
                        entry["name"],
                        entry["level"],
                        entry["dungeon_level"]
                    )
                )
        except (json.JSONDecodeError, KeyError, TypeError):
            self.heap = []

    def save(self):
        """Save heap data back to JSON file."""
        data = []
        for neg_score, timestamp, name, level, dungeon_level in self.heap:
            data.append({
                "name": name,
                "score": -neg_score,
                "level": level,
                "dungeon_level": dungeon_level,
                "timestamp": timestamp
            })

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def add_score(self, name, score, level, dungeon_level):
        """Add a new score and persist it."""
        entry = (
            -score,
            datetime.now().isoformat(timespec="seconds"),
            name,
            level,
            dungeon_level
        )
        heapq.heappush(self.heap, entry)
        self.save()

    def get_top_n(self, n=10):
        """Return top N rankings in descending score order."""
        top_entries = sorted(self.heap)[:n]

        rankings = []
        for rank, (neg_score, timestamp, name, level, dungeon_level) in enumerate(top_entries, start=1):
            rankings.append({
                "rank": rank,
                "name": name,
                "score": -neg_score,
                "level": level,
                "dungeon_level": dungeon_level,
                "timestamp": timestamp
            })
        return rankings