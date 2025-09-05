import chainlit as cl
from my_agent.my_agent import agent
from agents import Runner

@cl.on_message
async def main(msg: cl.Message):
    prompt = msg.content
    result = await Runner.run(agent, prompt)
    final_output = result.final_output
    print("Agent Response:", final_output)
    await cl.Message(content=final_output).send()