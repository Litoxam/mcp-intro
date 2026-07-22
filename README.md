# MCP Servers in Python

## Description

This project demonstrates how to build an MCP (Model Context Protocol) server in Python using FastMCP.

The server provides learning topics stored in a JSON file. An AI agent connects to the server through MCP, searches for topics, and retrieves detailed information to answer user questions.

---

## MCP Architecture Summary

### What is MCP?

The **Model Context Protocol (MCP)** is a standard way for an AI application to communicate with external services.

Instead of accessing data directly, the AI asks an MCP server to perform actions or provide information.

### Host

The **Host** is the application that runs the AI agent.

It starts the agent, connects to one or more MCP servers, and sends the user's requests.

**In this project:** `agent.py` is the Host.

### Client

The **MCP Client** communicates with an MCP server.

It sends tool requests and receives the server responses.

**In this project:** the MCP client is created inside `agent.py` to connect the agent to `learning_server.py`.

### Server

The **MCP Server** exposes capabilities that an AI can use.

It provides tools and resources.

**In this project:** `learning_server.py` is the MCP Server.

### Tools

Tools are functions that the AI can execute.

**In this project:**

- `search_topics`
- `get_topic_details`

### Resources

Resources are data that the AI can read.

**In this project:**

- `topics://catalog`

### Request Flow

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

The AI never reads the JSON file directly. It always asks the MCP server to execute one of its tools.

### Simple Example

1. The user asks for SQL.
2. The agent calls `search_topics()`.
3. The server searches `topics.json`.
4. The agent calls `get_topic_details()`.
5. The server returns the complete topic.
6. The AI answers the user.

### Why Use an MCP Server?

Using an MCP server separates the AI from the data source.

Today the server reads a JSON file. Later it could read a database or an API without changing the agent.

### Why Expose Only the Needed Capabilities?

An MCP server should expose only the tools and resources that are necessary.

This makes the application safer, simpler, and easier to maintain.

---

## Requirements

- Python 3
- FastMCP
- Google ADK
- Ollama
- Node.js (for MCP Inspector)

---

## Setup

Clone the repository.

Install the Python dependencies.

Start Ollama and make sure the required model is available.

---

## How to Run the Server

```bash
python server/learning_server.py
```

---

## How to Test the Server

### FastMCP Client

Start the server in HTTP mode.

```bash
fastmcp run server/learning_server.py:mcp --transport http --port 8000
```

Then run the test client.

### MCP Inspector

Install MCP Inspector.

```bash
npm install -g @modelcontextprotocol/inspector
```

Launch it.

```bash
npx @modelcontextprotocol/inspector python3 server/learning_server.py
```

The following were verified:

- Server starts correctly
- Tools are listed
- `search_topics` works
- `get_topic_details` works
- `topics://catalog` is available
- Invalid inputs return clear error messages

---

## How to Run the Agent

Start the MCP server.

Then run:

```bash
python3 client/agent.py
```

The agent connects to the MCP server and answers questions using its tools.

---

## Available Tools

### search_topics

Searches learning topics using keywords.

### get_topic_details

Returns the complete information for a selected topic.

---

## Available Resources

### topics://catalog

Returns the list of available learning topics.

---

## Third-Party MCP Server Review

### Selected Server

GitHub MCP Server

### What does it do?

The GitHub MCP Server lets an AI work with GitHub.

It can read repositories and manage issues, pull requests, commits, branches, and files.

### Local or Remote?

The server runs locally.

It connects to GitHub through the GitHub API.

### Tools and Resources

- Repositories
- Issues
- Pull requests
- Commits
- Branches
- Files

### Permissions

The server requires a GitHub Personal Access Token (PAT).

### One Risk

If the token has too many permissions, the AI could accidentally modify or delete GitHub resources.

### One Safety Measure

Use a token with only the permissions you need and give access only to the required repositories.

---

## Example Output

```
You: Explain SQL

Agent:

SQL is a language used to manage and query relational databases...
```

---

## Known Limitations

- Learning topics are stored in a JSON file.
- Search is based on simple keyword matching.
- The server does not use a database.
- The agent depends on a locally running Ollama model.

---

## Reflection

### What problem does MCP solve?

MCP provides a standard way for an AI to communicate with external services.

### What is the difference between an MCP tool and an MCP resource?

A tool performs an action. A resource provides data.

### What does your MCP server expose?

It exposes two tools (`search_topics` and `get_topic_details`) and one resource (`topics://catalog`).

### How does your agent use the MCP server?

The agent sends requests through the MCP client, receives the results, and uses them to answer the user.

### What should you check before using a third-party MCP server?

Check what it does, what tools it exposes, what permissions it requires, the risks, and how to use it safely.

### What limitation did you observe in your implementation?

The search function uses simple keyword matching, so it may miss some relevant topics if different words are used.