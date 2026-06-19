from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from agents.search_agent import search_web
from agents.ranking_agent import rank_results
from agents.scraper_agent import scrape_url
from agents.summary_agent import summarize_text

from pydantic import BaseModel
from agents.chat_agent import build_query


class ChatRequest(BaseModel):
    session_id: str
    message: str


app = FastAPI(
    title="Agentic Research Assistant",
    description="Web Research Assistant",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# ROOT
# ==========================================

@app.get("/")
def root():
    return {
        "status": "running",
        "project": "Agentic Research Assistant"
    }


# ==========================================
# SEARCH
# ==========================================

@app.get("/search")
def search(query: str):

    results = search_web(query)

    ranked_results = rank_results(results)

    return {
        "query": query,
        "count": len(ranked_results),
        "results": ranked_results
    }


# ==========================================
# SCRAPE
# ==========================================

@app.get("/scrape")
def scrape(url: str):

    return scrape_url(url)


# ==========================================
# SUMMARIZE
# ==========================================

@app.get("/summarize")
def summarize(url: str):

    scraped = scrape_url(url)

    if not scraped["success"]:
        return scraped

    summary = summarize_text(
        scraped["content"]
    )

    return {
        "url": url,
        "summary": summary
    }


# ==========================================
# RESEARCH
# ==========================================

@app.get("/research")
def research(query: str):

    search_results = search_web(query)

    ranked_results = rank_results(
        search_results
    )

    if len(ranked_results) == 0:

        return {
            "success": False,
            "message": "No results found"
        }

    top_sources = []

    for source in ranked_results:

        url = source["link"].lower()

        if any(
            bad in url
            for bad in [
                "login",
                "signin",
                "account",
                "careers",
                "jobs",
                "store",
                "shop"
            ]
        ):
            continue

        top_sources.append(source)

        if len(top_sources) == 3:
            break

    combined_content = ""

    for source in top_sources:

        try:

            scraped = scrape_url(
                source["link"]
            )

            if scraped["success"]:

                combined_content += (
                    scraped["content"]
                    + "\n\n"
                )

        except Exception as e:

            print("SCRAPE ERROR:", e)

    if not combined_content:

        return {
            "success": False,
            "message": "Unable to extract content"
        }

    summary_data = summarize_text(
        combined_content
    )

    return {
        "success": True,
        "query": query,
        "overview": summary_data["overview"],
        "details": summary_data["details"],
        "sources": [
            source["link"]
            for source in top_sources
        ]
    }


# ==========================================
# CHAT
# ==========================================

@app.post("/chat")
def chat(request: ChatRequest):

    query = build_query(
        request.session_id,
        request.message
    )

    search_results = search_web(query)

    ranked_results = rank_results(
        search_results
    )

    if len(ranked_results) == 0:

        return {
            "success": False,
            "message": "No results found"
        }

    top_sources = ranked_results[:2]

    combined_content = ""

    for source in top_sources:

        try:

            scraped = scrape_url(
                source["link"]
            )

            if scraped["success"]:

                combined_content += (
                    scraped["content"]
                    + "\n\n"
                )

        except Exception:
            pass

    if not combined_content:

        return {
            "success": False,
            "message": "Unable to extract content"
        }

    summary_data = summarize_text(
        combined_content
    )

    return {
        "success": True,
        "query": query,
        "overview": summary_data["overview"],
        "details": summary_data["details"],
        "sources": [
            source["link"]
            for source in top_sources
        ]
    }
