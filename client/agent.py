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

Always use the MCP tools before answering.

Do NOT explain your reasoning.
Do NOT describe which tools you are using.
Do NOT mention searches or intermediate steps.

1. Call search_topics.
2. Call get_topic_details.
3. Answer only with the returned information.
If nothing matches, clearly say that no matching topic was found.
Don't ask extra questions at the end of the response.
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
    ): # check if event is the final response
        if event.is_final_response() and event.content:
            for part in event.content.parts:
                if part.text:
                    response += part.text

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