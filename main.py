from agents import Runner, set_tracing_disabled
from my_agent.my_agent import agent

set_tracing_disabled(True)

prompt = "What is the largest city of Pakistan?"

result = Runner.run_sync(
    agent,
    prompt
)

print(result.final_output) # Command for execute simple agent

# uv run chainlit run chatbot.py = Command for Connect the Chainlit interface with the agent