# Standard Library
import asyncio
import os

# Google ADK - Agent
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# Google ADK - MCP
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import (
    StreamableHTTPConnectionParams,
)

# Google ADK - Execution
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

# Google GenAI
from google.genai.types import Content, Part

APP_NAME = "study_app"
USER_ID = "user"
SESSION_ID = "study_session"

# MCP tools
mcp_tools = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="http://localhost:8000/mcp"
    ),
    tool_filter=[
        "search_topics",
        "get_topic_details",
    ],
)

# Agent
agent = Agent(
    name="study_agent",
    model=LiteLlm(
        model=os.getenv("MODEL_NAME", "ollama_chat/ornith:latest")
    ),
    instruction="""
You are a programming study assistant.

Use only the information returned by the MCP server.

Workflow:
1. Call search_topics once using the user's original query.
2. If one topic is found, call get_topic_details with its id.
3. If no topic is found, answer exactly:
"I couldn't find information about this topic."

Rules:
- Do not rewrite the user's query.
- Do not call search_topics more than once.
- Do not answer from your own knowledge.
- Do not explain your reasoning.
- Do not mention the MCP server or the tools.

Very important !:
** Do not ask the user another question at the end **
""",
    tools=[mcp_tools],
)


async def main():
    # Session service
    session_service = InMemorySessionService()

    # Create session
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )

    # Runner
    runner = Runner(
        agent=agent,
        app_name=APP_NAME,
        session_service=session_service,
    )

    # User question
    query = input("What is your question? : \n")

    user_message = Content(
        role="user",
        parts=[
            Part(text=query)
        ]
    )

    response = ""

    # Run the agent
    async for event in runner.run_async(
            user_id=USER_ID,
            session_id=SESSION_ID,
            new_message=user_message,
    ): # return the last part.text
        if event.content and event.content.parts:
            response = event.content.parts[-1].text

    print("\n=== Response ===\n")
    print(response)

    # Checks if the dir exists before creating it
    if not os.path.exists("output"):
        os.mkdir("output")

    with open(
        "output/sample_agent_response.md",
        "w",
        encoding="utf-8",
    ) as f:
        f.write(response)


if __name__ == "__main__":
    asyncio.run(main())