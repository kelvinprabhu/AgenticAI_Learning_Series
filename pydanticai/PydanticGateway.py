from pydantic_ai import Agent

agent = Agent(
    'gateway/groq:openai/gpt-oss-120b'
)

result = agent.run_sync('Hello world!')
print(result)