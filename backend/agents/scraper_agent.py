import trafilatura


def scrape_url(url):

    try:

        downloaded = trafilatura.fetch_url(url)

        if not downloaded:
            return {
                "success": False,
                "content": "Failed to fetch URL"
            }

        content = trafilatura.extract(
            downloaded,
            include_comments=False,
            include_tables=True,
            include_links=True
        )

        return {
            "success": True,
            "content": content[:500000] if content else ""
        }

    except Exception as e:

        return {
            "success": False,
            "content": str(e)
        }