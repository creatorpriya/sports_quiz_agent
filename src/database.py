import json
import re


class SportsVectorDB:

    def __init__(self):
        self.documents = []

    def load_data(self, json_path):

        with open(json_path, "r", encoding="utf-8") as f:
            self.documents = json.load(f)

        print(f"Loaded {len(self.documents)} facts.")

    def count(self):
        return len(self.documents)

    def search(self, sport, top_k=5):

        sport = sport.lower()

        results = []

        for item in self.documents:

            if item["sport"].lower() != sport:
                continue

            score = 0

            fact = item["fact"].lower()

            words = re.findall(r"\w+", sport)

            for w in words:
                if w in fact:
                    score += 5

            score += len(fact.split())

            results.append((score, item["fact"]))

        results.sort(reverse=True)

        return [x[1] for x in results[:top_k]]