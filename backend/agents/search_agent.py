from ddgs import DDGS

print("SEARCH_AGENT_LOADED")

def search_web(query, max_results=50):

    results = []

    try:

        with DDGS() as ddgs:

            search_results = list(
                ddgs.text(
                    query,
                    max_results=max_results
                )
            )

            print("RESULTS FOUND:", len(search_results))

            for item in search_results:

                results.append(
                    {
                        "title": item.get("title", ""),
                        "link": item.get("href", ""),
                        "snippet": item.get("body", "")
                    }
                )

    except Exception as e:

        print("SEARCH ERROR:", e)

    return results