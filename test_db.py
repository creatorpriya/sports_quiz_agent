from src.database import SportsVectorDB

db = SportsVectorDB()

db.load_data("data/sports_facts.json")

print(db.count())

print()

for fact in db.search("Cricket"):
    print(fact)