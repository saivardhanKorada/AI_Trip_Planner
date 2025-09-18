from utils.place_info_search import TavilyPlaceSearchTool
from typing import List
from langchain.tools import tool

class PlaceSearchTool:
    def __init__(self):
        self.tavily_search = TavilyPlaceSearchTool()
        self.place_search_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        @tool
        def search_attractions(place: str) -> str:
            """Searches for tourist attractions in a place using Tavily."""
            result = self.tavily_search.tavily_search_attractions(place)
            return f"Attractions in {place}:\n{result}"

        @tool
        def search_restaurants(place: str) -> str:
            """Searches for restaurants in a place using Tavily."""
            result = self.tavily_search.tavily_search_restaurants(place)
            return f"Restaurants in {place}:\n{result}"

        @tool
        def search_activities(place: str) -> str:
            """Searches for activities in a place using Tavily."""
            result = self.tavily_search.tavily_search_activity(place)
            return f"Activities in {place}:\n{result}"

        @tool
        def search_transportation(place: str) -> str:
            """Searches for transportation options in a place using Tavily."""
            result = self.tavily_search.tavily_search_transportation(place)
            return f"Transportation in {place}:\n{result}"

        return [search_attractions, search_restaurants, search_activities, search_transportation]
