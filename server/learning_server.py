from fastmcp import FastMCP
import json


mcp = FastMCP("Programming Learning Server")

@mcp.tool
def search_topics(query: str) -> list[dict]:
    """Search programming topics by title.
       Returns matching topics
       or "No matching topic found" if there is no match.
    """
    print(f"[TOOL] search_topics(query='{query}')")
    with open("data/topics.json", "r") as file:
        topics = json.load(file)

    result = []
    query = query.lower()

    for topic in topics:
        title = topic["title"].lower()

        if title in query or query in title:
            result.append({
                "id": topic["id"],
                "title": topic["title"],
                "summary": topic["summary"],
            })

    if not result:
        return []

    return result

@mcp.tool
def get_topic_details(topic_id: str) -> dict:
    """Return full information for a topic by id."""
    print(f"[TOOL] get_topic_details(topic_id='{topic_id}')")

    with open("data/topics.json", "r") as file:
        topics = json.load(file)

    topic_id = topic_id.strip().lower()

    for topic in topics:
        if topic["id"].lower() == topic_id:
            return topic


    return {}

@mcp.resource("topic://catalog")
def get_topic_catalog() -> str:
    """Return the list of available topic ids and titles."""
    with open("data/topics.json", "r") as file:
        topics = json.load(file)
    catalog = []

    for topic in topics:
        catalog.append({
            "id": topic["id"],
            "title": topic["title"]
        })
    # Indentation for more visibility
    return json.dumps(catalog, indent=2)



if __name__ == "__main__":
# run with 'fastmcp run server/learning_server.py:mcp --transport http --port 8000'
    mcp.run()