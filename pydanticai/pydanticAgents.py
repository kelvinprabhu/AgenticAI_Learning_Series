from pydantic_ai import Agent, RunContext
"""
Roulette Agent Module

This module demonstrates a Pydantic AI agent that simulates a roulette wheel game.
The agent uses the Groq API with an OpenAI-compatible language model to determine
if a customer's chosen number matches the winning number.

Components:
    Agent Configuration:
        - Model: groq:openai/gpt-oss-120b (Groq's open-source model via OpenAI API)
        - deps_type: int (the winning number passed as dependencies)
        - output_type: bool (returns True/False for win/loss)
        - system_prompt: Instructs the agent to use the roulette_wheel tool
        - instrument: True (enables detailed logging/instrumentation)

    Tools:
        - roulette_wheel(ctx: RunContext[int], square: int) -> str:
            Checks if the provided square number matches the winning number
            from context dependencies.
            
            Args:
                ctx: RunContext containing the winning number in deps
                square: The customer's chosen square number
                
            Returns:
                'winner' if square matches the winning number, 'loser' otherwise

    Execution:
        - Runs synchronously with natural language input
        - Takes a user query about betting on a square
        - Passes the winning number as deps parameter
        - Returns agent result object containing all response components

    Result Components:
        - result.output: Boolean value (True/False) indicating win/loss
        - result.messages: List of messages in the conversation
        - result.usage: Token usage statistics
        - result.all_messages(): Complete message history
"""
import os
import dotenv
import json
dotenv.load_dotenv()
roulette_agent = Agent(  
    'groq:openai/gpt-oss-120b',
    deps_type=int,
    output_type=bool,
    system_prompt=(
        'Use the `roulette_wheel` function to see if the '
        'customer has won based on the number they provide.'
    ),
    instrument=True,
)


@roulette_agent.tool
async def roulette_wheel(ctx: RunContext[int], square: int) -> str:  
    """check if the square is a winner"""
    print(f"Checking square {square} against winning number {ctx.deps}")
    return 'winner' if square == ctx.deps else 'loser'


# Run the agent
success_number = 18  
result = roulette_agent.run_sync('Put my money on square eighteen', deps=success_number)
result.all_messages_json()

# print("=" * 60)
# print(f"[result]              {result}")
# print(f"[result.output]       {result.output}")

# usage_info = result.usage()
# print(f"\n[result.usage()]")
# print(f"  input_tokens:       {usage_info.input_tokens}")
# print(f"  output_tokens:      {usage_info.output_tokens}")
# print(f"  total_tokens:       {usage_info.input_tokens + usage_info.output_tokens}")
# print(f"  details:            {usage_info}")

# all_messages = result.all_messages()
# print(f"\n[result.all_messages()]  ({len(all_messages)} messages)")
# for i, msg in enumerate(all_messages):
#     print(f"\n  -- Message {i} ({msg.__class__.__name__}) --")
#     if hasattr(msg, 'parts'):
#         for j, part in enumerate(msg.parts):
#             part_type = part.__class__.__name__
#             print(f"    Part {j} [{part_type}]:")
#             if part_type == 'SystemPromptPart':
#                 print(f"      content: {part.content}")
#             elif part_type == 'UserPromptPart':
#                 print(f"      content: {part.content}")
#             elif part_type == 'TextPart':
#                 print(f"      content: {part.content}")
#             elif part_type == 'ToolCallPart':
#                 print(f"      tool_name:    {part.tool_name}")
#                 print(f"      args:         {part.args}")
#                 print(f"      tool_call_id: {part.tool_call_id}")
#             elif part_type == 'ToolReturnPart':
#                 print(f"      tool_name:    {part.tool_name}")
#                 print(f"      content:      {part.content}")
#                 print(f"      tool_call_id: {part.tool_call_id}")
#             elif part_type == 'ThinkingPart':
#                 print(f"      content: {part.content[:200]}{'...' if len(part.content) > 200 else ''}")
#             else:
#                 print(f"      {part}")

# print(f"\n[result.all_messages_json()] (raw JSON snippet)")
# import json
# messages_json = json.loads(result.all_messages_json())
# print(json.dumps(messages_json, indent=2)[:2000])
# print("=" * 60)
