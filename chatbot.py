import chainlit as cl
from my_agent.my_agent import agent
from agents import Runner

@cl.on_message
async def main(msg:cl.Message):
    prompt = msg.content
    result = await Runner.run(agent, prompt)
    print(result)
    await cl.Message(content=result.final_output).send()