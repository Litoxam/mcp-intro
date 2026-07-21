from fastmcp import FastMCP
import json

mcp = FastMCP("Programming Learning Server")

@mcp.tool
def search_topics(query: str) -> list[dict] | str:
    """Search programming topics by title.
       Returns matching topics
       or "No matching topic found" if there is no match.
    """
    with open("data/topics.json", "r") as file:
        topics = json.load(file)

    result = []

    for topic in topics:
        if query in topic["title"]:
            result.append(topic)
    if not result:
        return "No matching topic found"
    return result

if __name__ == "__main__":
    print ("Query 1 1 : \n")
    print(search_topics("HTTP"))
    print("\n")
    print("Query 2 : \n")
    print (search_topics("GET"))
    mcp.run()