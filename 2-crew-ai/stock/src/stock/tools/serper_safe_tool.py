from typing import Any, Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field

from crewai_tools import SerperDevTool


class SerperSafeInput(BaseModel):
    """Input schema that tolerates dict-shaped inputs from agents and coerces to string."""
    search_query: Any = Field(..., description="Search query (string). Dicts with 'value' or 'query_terms' will be coerced.")


class SerperSafeTool(BaseTool):
    name: str = "Search the internet with Serper"
    description: str = (
        "A tool that searches the internet. Provide a plain text query."
    )
    args_schema: Type[BaseModel] = SerperSafeInput

    def _run(self, search_query: Any) -> str:
        # Accept both a plain string or a dict produced by some agent formats
        if isinstance(search_query, dict):
            query = (
                search_query.get("value")
                or search_query.get("query_terms")
                or search_query.get("q")
                or str(search_query)
            )
        else:
            query = str(search_query)

        tool = SerperDevTool()
        # SerperDevTool expects a plain string argument named 'search_query'
        try:
            return tool._run(search_query=query)  # type: ignore[arg-type]
        except Exception:
            # Fallback to generic run interface if available
            try:
                return tool.run({"search_query": query})  # type: ignore[call-arg]
            except Exception as e:
                return f"Serper search failed: {e}"


