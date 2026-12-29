"""Episode 01 — Your First Modern LangChain v1.x Agent.

Video: https://youtu.be/lCb6YMu_UY0
"""
from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()


def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return f"It's currently 24°C and sunny in {city}."


if __name__ == "__main__":
    agent = create_agent(
        model="google_genai:gemini-2.5-flash-lite",
        tools=[get_weather],
        system_prompt="You are a concise, helpful travel assistant.",
    )
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "Should I bring a jacket to Bengaluru today?"}]}
    )
    print(result["messages"][-1].content_blocks)
