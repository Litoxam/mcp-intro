# MCP Architecture Summary

## What is MCP?

The **Model Context Protocol (MCP)** is a standard way for an AI application to communicate with external services.

Instead of accessing data directly, the AI asks an MCP server to perform actions or provide information.

---

## MCP Components

### Host

The **Host** is the application that runs the AI agent.

It starts the agent, connects to one or more MCP servers, and sends the user's requests.

**In this project:** `agent.py` is the Host.

---

### Client

The **MCP Client** communicates with an MCP server.

It sends tool requests and receives the server responses.

**In this project:** the MCP client is created inside `agent.py` to connect the agent to `learning_server.py`.

---

### Server

The **MCP Server** exposes capabilities that an AI can use.

It provides **tools** and **resources** to the client.

**In this project:** `learning_server.py` is the MCP Server.

---

### Tools

Tools are functions the AI can execute.

Examples:

- Search data
- Read a topic
- Create a file
- Call an API

**In this project:** the server provides two tools:

- `search_topics`
- `get_topic_details`

---

### Resources

Resources are data that the AI can read.

**In this project:** the server exposes one resource:

- `topics://catalog`

This resource contains the list of available learning topics.

## Request Flow

A typical request follows these steps:

```text
User
   │
   ▼
Host (agent.py)
   │
   ▼
MCP Client
   │
   ▼
MCP Server (learning_server.py)
   │
   ▼
Tool
   │
   ▼
topics.json
   │
   ▼
Response
```

In this project, the server reads the data from `topics.json`. The AI never accesses the file directly. It always asks the MCP server to use one of its tools.


---

## Simple Example

1. The user asks:

```
I want to learn SQL.
```

2. The agent calls:

```
search_topics("SQL")
```

3. The server searches the JSON file.

4. The server returns the matching topic.

5. The agent calls:

```
get_topic_details(topic_id)
```

6. The server returns the complete topic.

7. The AI answers the user.

---

## Why Use an MCP Server?

Using an MCP server keeps the AI independent from the data source.

Today the server reads a JSON file.

Later it could read:

- a database
- a REST API
- another service

without changing the agent.

---

## Why Expose Only the Needed Capabilities?

An MCP server should expose only the tools and resources that are necessary.

This makes the application:

- safer
- easier to maintain
- easier to understand

---

# Running the MCP Server

Start the server with:

```bash
python server/learning_server.py
```

The server starts and waits for MCP client connections.

---

# Testing the MCP Server

The server was tested using two methods.

## 1. FastMCP Client

The server normally uses the **stdio** transport.

For testing, it was temporarily started in **HTTP** mode.

### Start the server

```bash
fastmcp run server/learning_server.py:mcp --transport http --port 8000
```

The server is available at:

```text
http://localhost:8000/mcp
```

### Test client

```python
import asyncio
from fastmcp import Client

client = Client("http://localhost:8000/mcp")

async def main():
    async with client:
        result = await client.call_tool(
            "search_topics",
            {"query": "SQL"}
        )
        print(result)

asyncio.run(main())
```

### Sample Output

```text
CallToolResult(
    data="SQL : ['SQL methods are used to manage and query data.']"
)
```

---

## 2. MCP Inspector

### Install

```bash
npm install -g @modelcontextprotocol/inspector
```

### Launch

```bash
npx @modelcontextprotocol/inspector python3 server/learning_server.py
```

The following checks were completed:

- Server starts correctly
- Tools are listed
- `search_topics` works
- `get_topic_details` works
- `topics://catalog` is available
- Invalid requests return clear error messages

### Sample Invalid Input

```json
{
  "query": "decorators"
}
```

### Output

```text
Error: No matching topic found
```

---

# Third-Party MCP Server Review

## Selected Server

GitHub MCP Server

## What Does It Do?

The GitHub MCP Server lets an AI work with GitHub.

It can read repositories and manage issues, pull requests, commits, branches, and files.

---

## Local or Remote?

The server runs locally.

It connects to GitHub through the GitHub API.

---

## Tools and Resources

The server can access:

- Repositories
- Issues
- Pull requests
- Commits
- Branches
- Files

---

## Permissions

The server requires a GitHub Personal Access Token (PAT).

The permissions depend on the scopes granted to the token.

---

## One Risk

If the token has too many permissions, the AI could accidentally modify or delete GitHub resources.

---

## One Safety Measure

Create a token with only the permissions you need.

Give access only to the repositories used by the project.

---

# Verification Checklist

- ✅ Server starts correctly
- ✅ Tools are available
- ✅ `search_topics` works
- ✅ `get_topic_details` works
- ✅ `topics://catalog` can be read
- ✅ Invalid requests return clear error messages