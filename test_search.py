from src.search import SportsSearch

search = SportsSearch()

results = search.search("Latest Cricket News")

print("Results:", len(results))

for i, r in enumerate(results, 1):
    print(f"\nResult {i}")
    print("-" * 40)
    print(r)