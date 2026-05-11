import config
from langchain.agents import create_agent

def get_weather(city: str) -> str:
    """Get weather for a given city"""  
    return f"It's always sunny in {city}!"

def post_greetings() -> str:
    """Greet the user"""
    return f"Hey, hi there!"

agent = create_agent(
    model="google_genai:gemini-2.5-flash-lite",
    tools=[get_weather, post_greetings],
    system_prompt="You are to answer about the weather for a provided city if prompted and greet the user when they start a convo",
)

result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "Hey, what can you do?"},
            {"role":"user", "content": "What's the weather in San Francisco?"}
        ]
    }
)

print(result["messages"][-1].content_blocks)