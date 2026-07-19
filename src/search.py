from ddgs import DDGS


class SportsSearch:

    def search(self, query, max_results=3):

        results = []

        try:
            with DDGS() as ddgs:

                search_results = ddgs.text(
                    query,
                    max_results=max_results
                )

                for item in search_results:
                    body = item.get("body", "")
                    title = item.get("title", "")

                    if title:
                        results.append(f"{title}\n{body}")

        except Exception as e:
            print("Search Error:", e)

        return results