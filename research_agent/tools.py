from tavily import TavilyClient
from research_agent.config import TAVILY_API_KEY

tavily = TavilyClient(api_key=TAVILY_API_KEY)


def web_search(query: str, max_results: int = 4) -> list[dict]:
    """Execute web search using Tavily."""
    try:
        response = tavily.search(
            query=query,
            max_results=max_results,
            search_depth="advanced",
            include_raw_content=False,
        )
        results = []
        for r in response.get("results", []):
            results.append({
                "title": r.get("title", ""),
                "url": r.get("url", ""),
                "content": r.get("content", ""),
            })
        return results
    except Exception as e:
        print(f"Search error: {e}")
        return []


def format_search_results(results: list[dict]) -> str:
    """Format search results for LLM consumption."""
    if not results:
        return "No results found."
    formatted = []
    for i, r in enumerate(results, 1):
        formatted.append(
            f"[Source {i}]\nTitle: {r['title']}\nURL: {r['url']}\nContent: {r['content']}\n"
        )
    return "\n".join(formatted)
