from fastmcp import FastMCP
import requests

mcp = FastMCP("simple-search-server")

@mcp.tool
def search(query: str) -> list:
    """Search for a query using DuckDuckGo API"""
    url = "https://api.duckduckgo.com/"
    params = {"q": query, "format": "json", "no_html": 1}
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        results = []
        if data.get("Abstract"):
            results.append({"content": data["Abstract"]})
        if data.get("RelatedTopics"):
            for topic in data["RelatedTopics"][:3]:
                if "Text" in topic and "FirstURL" in topic:
                    results.append({"content": topic["Text"], "url": topic["FirstURL"]})
        if not results:
            results.append({"content": "No results found"})
        
        return results
    except Exception as e:
        return [{"error": str(e)}]

if __name__ == "__main__":
    mcp.run()