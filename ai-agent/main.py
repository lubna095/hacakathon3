import asyncio
import json
import logging
import os # Added for path manipulation
import sys # Added for sys.executable
import subprocess # Still needed for managing the server process directly if stdio_client doesn't fully abstract it
from openai import OpenAI
from dotenv import load_dotenv # Import load_dotenv

# Corrected MCP imports
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client # Corrected import

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    load_dotenv() # Load environment variables from .env
    logger.info("AI Agent starting...")

    # Initialize OpenAI client
    # Ensure OPENAI_API_KEY is set in your environment variables
    openai_client = OpenAI()

    # Define the server parameters for stdio_client
    server_command = [sys.executable, os.path.abspath("../mcp_server/main.py")]
    logger.info(f"Starting MCP server with command: {' '.join(server_command)}")

    server_params = StdioServerParameters(
        command=server_command[0],
        args=server_command[1:],
        env=os.environ.copy() # Pass environment variables
    )

    mcp_session = None

    try:
        # Wrap the stdio_client in a context manager to get streams
        async with stdio_client(server=server_params) as streams:
            # Initialize the session inside it using the provided streams
            async with ClientSession(streams[0], streams[1]) as session:
                mcp_session = session
                
                # Initialize the session
                await mcp_session.initialize()
                logger.info("MCP Session initialized.")

                logger.info("Connecting to MCP server and discovering tools...")
                
                # List tools using the new method
                tool_list_response = await mcp_session.list_tools()
                
                discovered_tools = tool_list_response.tools
                logger.info(f"Discovered tools: {[tool.name for tool in discovered_tools]}")

                # Prepare tools for OpenAI
                openai_tools = []
                for tool in discovered_tools:
                    logger.debug(f"Tool '{tool.name}' input_schema: {tool.inputSchema}")
                    openai_tools.append({
                        "type": "function",
                        "function": {
                            "name": tool.name,
                            "description": tool.description,
                            "parameters": tool.inputSchema if hasattr(tool, 'input_schema') else {},
                        },
                    })
                
                messages = [{"role": "system", "content": "You are a helpful AI assistant that manages tasks. Use the available tools to assist the user. When adding a task, you must use the 'manage_tasks' tool with `action='add'` and provide a `title` for the task."}]

                print("AI Agent is ready. Type 'exit' to quit.")
                while True:
                    user_message = await asyncio.get_event_loop().run_in_executor(None, input, "You: ")
                    if user_message.lower() == 'exit':
                        break

                    messages.append({"role": "user", "content": user_message})

                    # Specific handling for "add task"
                    if user_message.lower().strip().startswith("add task"):
                        parts = user_message.strip().split(maxsplit=2)
                        if len(parts) > 2:
                            task_title = parts[2]
                            logger.info(f"User requested to add task: {task_title}")
                            try:
                                tool_result_obj = await mcp_session.call_tool("manage_tasks", arguments={"action": "add", "title": task_title})
                                tool_result_content = tool_result_obj.content[0].text if tool_result_obj and tool_result_obj.content else "Unknown result"
                                
                                messages.append({"role": "tool", "tool_call_id": "manual_add_task", "name": "manage_tasks", "content": json.dumps({"result": tool_result_content})})
                                print(f"Agent: Task added successfully: {tool_result_content}")
                            except Exception as e:
                                print(f"Agent: Error adding task: {e}")
                        else:
                            print("Agent: Please specify a task title, e.g., 'add task Buy groceries'")
                        continue

                    # Use OpenAI for general messages and tool suggestions
                    response = openai_client.chat.completions.create(
                        model="gpt-4o",
                        messages=messages,
                        tools=openai_tools,
                        tool_choice="auto",
                    )

                    response_message = response.choices[0].message
                    tool_calls = response_message.tool_calls

                    if tool_calls:
                        messages.append(response_message)
                        for tool_call in tool_calls:
                            function_name = tool_call.function.name
                            function_args = json.loads(tool_call.function.arguments)
                            
                            logger.info(f"LLM requested tool call: {function_name}({function_args})")
                            
                            try:
                                tool_result_obj = await mcp_session.call_tool(function_name, arguments=function_args)
                                tool_result_content = tool_result_obj.content[0].text if tool_result_obj and tool_result_obj.content else "Unknown result"
                                
                                messages.append({
                                    "tool_call_id": tool_call.id,
                                    "role": "tool",
                                    "name": function_name,
                                    "content": json.dumps({"result": tool_result_content}),
                                })
                                print(f"Agent: Executed tool {function_name}. Result: {tool_result_content}")
                            except Exception as e:
                                error_message = f"Error executing tool {function_name}: {e}"
                                messages.append({
                                    "tool_call_id": tool_call.id,
                                    "role": "tool",
                                    "name": function_name,
                                    "content": json.dumps({"error": error_message}),
                                })
                                print(f"Agent: {error_message}")
                        
                        second_response = openai_client.chat.completions.create(
                            model="gpt-4o",
                            messages=messages,
                        )
                        print(f"Agent: {second_response.choices[0].message.content}")
                        messages.append(second_response.choices[0].message)

                    elif response_message.content:
                        print(f"Agent: {response_message.content}")
                        messages.append(response_message)
                
    except Exception as e:
        logger.error(f"An error occurred in the AI Agent: {e}", exc_info=True)
    finally:
        logger.info("AI Agent shutting down.")


if __name__ == "__main__":
    asyncio.run(main())