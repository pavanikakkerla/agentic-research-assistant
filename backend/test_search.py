from duckduckgo_search import DDGS

try:
    with DDGS() as ddgs:
        results = list(
            ddgs.text(
                "microsoft",
                max_results=5
            )
        )

    print("\nRESULTS:\n")
    print(results)

except Exception as e:
    print("ERROR:")
    print(e)