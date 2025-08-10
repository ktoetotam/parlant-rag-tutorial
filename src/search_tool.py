from parlant.sdk import tool, ToolContext, ToolResult, ToolParameterOptions
from typing import Optional, Annotated
from my_rag import retrieve_topk

@tool
async def search_papers(
    context: ToolContext,
    query: Annotated[
        Optional[str],
        ToolParameterOptions(
            source="customer",
            description="User’s question to search in papers",
            significance="Needed to find relevant passages"
        )
    ] = None,
    top_k: int = 5,
) -> ToolResult:
    if not query:
        return ToolResult(
            data={
                "results": [],
                "notice": "Tell me what to look for (term, method, or section)."
            }
        )

    hits = retrieve_topk(query, k=top_k) or []
    if not hits:
        return ToolResult(
            data={
                "query": query,
                "results": [],
                "notice": f"No relevant passages found for {query!r}."
            }
        )

    results = []
    for i, h in enumerate(hits, 1):
        src = (h.get("source", "").rsplit("/", 1)[-1]) or h.get("source", "")
        text = h.get("text", "")
        display = (text[:800] + "...") if len(text) > 800 else text
        results.append({"source": src, "text": display, "relevance_rank": i})

    # If you want a preformatted string for the agent, put it in data too
    formatted = "\n\n".join(
        f"**{r['relevance_rank']}. From {r['source']}:**\n{r['text']}"
        for r in results
    )

    return ToolResult(
        data={
            "query": query,
            "results": results,
            "count": len(results),
            "formatted": formatted
        }
    )

TOOLS = [search_papers]
