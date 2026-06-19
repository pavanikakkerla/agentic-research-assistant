def score_url(url):

    url = url.lower()

    score = 0

    # High quality sources

    if "wikipedia.org" in url:
        score += 100

    if ".gov" in url:
        score += 95

    if ".edu" in url:
        score += 90

    if "reuters.com" in url:
        score += 90

    if "forbes.com" in url:
        score += 85

    if "linkedin.com" in url:
        score += 80

    # Penalize low quality research sources

    bad_words = [
        "login",
        "signin",
        "account",
        "careers",
        "jobs",
        "store",
        "shop"
    ]

    for word in bad_words:

        if word in url:
            score -= 50

    # Generic website bonus

    if ".com" in url:
        score += 30

    return score


def rank_results(results):

    for result in results:

        result["score"] = score_url(
            result["link"]
        )

    results = sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )

    return results