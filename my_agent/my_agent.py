 
from agents import Agent
from my_confg.gemini_confg import MODEL

agent = Agent(
    name = "simple_agent",
    instructions = "You are a helpful assistant.",
    model=MODEL
)  