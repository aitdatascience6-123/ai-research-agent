
from search import deep_search


def conduct_research(topic):

    print("\nResearching your topic...")

    results = deep_search(topic)

    research_data = ""

    for i, result in enumerate(results, start=1):

        title = result.get("title", "")
        content = result.get("content", "")
        url = result.get("url", "")

        research_data += f"""
Source {i}
Title: {title}
Information: {content}
Website: {url}

"""

    return research_data
