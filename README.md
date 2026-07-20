## MCP Architecture Summary

### What is MCP?

MCP is a protocol that allows an AI to communicate with external services in a standard way.

### What does an MCP host do?

The host runs the AI and manages its connections to MCP servers.

### What does an MCP client do?

The client sends requests to an MCP server and receives its responses.

### What does an MCP server do?

The server provides the tools and resources that the AI can use.

### What are tools?

Tools are actions the AI can execute, such as searching data or performing a task.

### What are resources?

Resources are data the AI can read, such as a file containing learning topics.

### Simple example

An agent asks the server for information about a Python topic. The server reads the topic data and sends it back so the agent can answer the user.

### Why expose only the needed capabilities?

A server should expose only the tools and resources it needs. This keeps the system simpler, safer, and easier to maintain.