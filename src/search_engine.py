import os
from exa_py import Exa


class SearchEngine:
    """Handles web searches using the Exa API."""

    def __init__(self):
        api_key = os.getenv("EXA_API_KEY")

        if not api_key:
            raise ValueError("EXA_API_KEY is not configured.")

        self.exa = Exa(api_key=api_key)

    def search(self, query, num_results=8, domain=None):
        """
        Search the web using Exa.

        Args:
            query: User's search query.
            num_results: Number of results to retrieve.
            domain: Optional website domain filter.

        Returns:
            A list of search results.
        """

        if not query or not query.strip():
            raise ValueError("Search query cannot be empty.")

        if not 1 <= num_results <= 10:
            raise ValueError("Number of results must be between 1 and 10.")

        search_options = {
            "type": "auto",
            "num_results": num_results,
            "contents": {
                "highlights": True
            }
        }

        if domain:
            search_options["include_domains"] = [domain]

        response = self.exa.search(
            query,
            **search_options
        )

        results = []

        for item in response.results:

            results.append({
                "title": item.title or "Untitled",
                "url": item.url,
                "highlights": item.highlights or [],
                "published_date": item.published_date
            })

        return results
