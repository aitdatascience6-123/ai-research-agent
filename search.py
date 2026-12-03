
from dotenv import load_dotenv
from tavily import TavilyClient
import os

# API keys load karna
load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

# Tavily connect karna
tavily = TavilyClient(api_key=api_key)


def deep_search(query):

    print("\nSearching the internet...")

    response = tavily.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    return response["results"]
