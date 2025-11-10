import requests
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

class NewsInput(BaseModel):
    """Input for the news search tool"""
    query: str = Field(..., description="The topic, sector, or company to search news for")

class NewsTool(BaseTool):
    name: str = "Financial News Fetcher"
    description: str = "Fetches trending news and financial updates for a given sector or company"
    args_schema: Type[BaseModel] = NewsInput

    def _run(self, query: str) -> str:
        api_key = "YOUR_MARKETAUX_API_KEY"
        url = f"https://api.marketaux.com/v1/news/all?filter_entities=true&language=en&limit=5&api_token={api_key}&q={query}"

        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                articles = data.get("data", [])
                if not articles:
                    return f"No recent news found for {query}."

                result = []
                for article in articles[:5]:
                    title = article.get("title")
                    source = article.get("source")
                    summary = article.get("snippet")
                    result.append(f"📰 {title}\nSource: {source}\nSummary: {summary}\n")

                return "\n\n".join(result)
            else:
                return f"Failed to fetch news. API responded with {response.status_code}"
        except Exception as e:
            return f"Error fetching news: {str(e)}"