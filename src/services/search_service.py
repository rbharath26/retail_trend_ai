from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
import logging

logger = logging.getLogger(__name__)

class SearchService:
    def __init__(self):
        self.ddg = DuckDuckGoSearchRun()

    def search(self, query: str) -> str:
        """
        Executes a web search for the given query and returns the results as a string.
        """
        logger.info(f"Searching for: {query}")
        try:
            results = self.ddg.run(query)
            return results
        except Exception as e:
            logger.error(f"Search failed for query '{query}': {e}")
            return ""

search_service = SearchService()
