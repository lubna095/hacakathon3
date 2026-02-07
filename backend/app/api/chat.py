
import asyncio
import json
import logging
import os
import sys
import traceback
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
from uuid import UUID

# Corrected MCP imports
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Imports for authentication
from app.models import User
from app.core.security import get_current_user


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Adjust path to import from mcp_server, which is tricky due to project structure.
# This assumes the server is run from the 'backend' directory.
# A more robust solution would be a better project structure or packaging.
mcp_server_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "mcp_server", "main.py"))

class AIAgent:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(AIAgent, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, 'initialized'):
            load_dotenv()
            openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
            if not openrouter_api_key:
                raise ValueError("OPENROUTER_API_KEY environment variable not set.")
            self.openai_client = OpenAI(
                base_url="https://openrouter.ai/api/v1",
                api_key=openrouter_api_key,
                default_headers={"HTTP-Referer": "http://localhost:3000", "X-Title": "TodoApp"},
            )
            self.mcp_session = None
            self.openai_tools = []
            # Start with a system message. We will clear and add to this list for each conversation.
            self.messages = [{"role": "system", "content": "You are an expert task management assistant. Your primary function is to use the 'manage_tasks' tool. When a user asks to add, delete, list, or update a task, you MUST call the 'manage_tasks' tool. Do not respond with text. You must only respond with a tool call."}]
            self.initialized = False
            self.stdio_client_cm = None
            self.session_cm = None
            logger.info("AIAgent instance created.")

    async def initialize(self):
        if self.initialized:
            return

        logger.info("Initializing AIAgent...")
        server_command = [sys.executable, mcp_server_path]
        server_params = StdioServerParameters(
            command=server_command[0],
            args=server_command[1:],
            env=os.environ.copy()
        )

        try:
            self.stdio_client_cm = stdio_client(server=server_params)
            self.streams = await self.stdio_client_cm.__aenter__()
            self.session_cm = ClientSession(self.streams[0], self.streams[1])
            self.mcp_session = await self.session_cm.__aenter__()

            await self.mcp_session.initialize()
            logger.info("MCP Session initialized.")

            tool_list_response = await self.mcp_session.list_tools()
            discovered_tools = tool_list_response.tools
            logger.info(f"Discovered tools: {[tool.name for tool in discovered_tools]}")

            for tool in discovered_tools:
                # Manually define the correct schema for manage_tasks to fix the empty-parameter bug.
                if tool.name == "manage_tasks":
                    parameters = {
                        "type": "object",
                        "properties": {
                            "action": {"type": "string", "enum": ["add", "update", "delete", "list"]},
                            "title": {"type": "string", "description": "The title of the task."},
                            "task_id": {"type": "string", "description": "The ID of the task to update or delete."},
                            "status": {"type": "boolean", "description": "The completion status of the task (True for complete, False for incomplete)."}
                        },
                        "required": ["action"]
                    }
                else:
                    # Fallback for any other tools that might be discovered
                    parameters = tool.inputSchema if hasattr(tool, 'input_schema') else {}

                self.openai_tools.append({
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": parameters,
                    },
                })
            self.initialized = True
            logger.info("AIAgent initialized successfully.")
        except Exception as e:
            logger.error(f"Failed to initialize AIAgent: {e}", exc_info=True)
            await self.shutdown()
            raise

    async def shutdown(self):
        logger.info("Shutting down AIAgent.")
        if self.session_cm:
            await self.session_cm.__aexit__(None, None, None)
        if self.stdio_client_cm:
            await self.stdio_client_cm.__aexit__(None, None, None)
        self.initialized = False

    async def chat(self, user_message: str, user_id: UUID) -> str:
        try:
            if not self.initialized:
                await self.initialize()

            # Use a temporary message list for each chat to not persist conversation history across users
            messages = self.messages + [{"role": "user", "content": user_message}]

            logger.info(f"Sending tools to OpenRouter: {json.dumps(self.openai_tools, indent=2)}")
            response = self.openai_client.chat.completions.create(
                model="openai/gpt-3.5-turbo",
                messages=messages,
                tools=self.openai_tools,
                tool_choice="auto",
            )

            response_message = response.choices[0].message
            tool_calls = response_message.tool_calls

            if tool_calls:
                # Assuming only one tool call per turn for simplicity.
                tool_call = tool_calls[0]
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)

                # Argument Repair Logic: A safety net for the AI's potential mistakes.
                if 'task_title' in function_args:
                    function_args['title'] = function_args.pop('task_title')
                
                # Inject the user_id to enforce user-specific actions
                function_args['user_id'] = str(user_id)

                logger.info(f"LLM requested tool call for user {user_id}: {function_name}({function_args})")

                try:
                    tool_result_obj = await self.mcp_session.call_tool(function_name, arguments=function_args)
                    # Directly return the result from the tool
                    agent_response = tool_result_obj.content[0].text if tool_result_obj and tool_result_obj.content else "Tool executed but returned no result."
                except Exception as e:
                    error_message = f"Error executing tool {function_name}: {e}"
                    logger.error(error_message, exc_info=True)
                    # Return the error as the response
                    agent_response = f"Error: {error_message}"

            elif response_message.content:
                agent_response = response_message.content
            else:
                agent_response = "I don't have a response for that."

            return agent_response
        except Exception as e:
            logger.error(f"Error in chat method: {e}", exc_info=True)
            print("--- TRACEBACK ---")
            print(traceback.format_exc())
            print("-----------------")
            return f"AI Error: {str(e)}"

# Global agent instance
agent = AIAgent()

router = APIRouter()

class ChatMessage(BaseModel):
    message: str

@router.post("/")
async def chat_endpoint(
    *,
    chat_message: ChatMessage,
    current_user: User = Depends(get_current_user)
):
    try:
        # Check if the agent is initialized, if not, wait for it.
        if not agent.initialized:
            for _ in range(30): # Wait for max 30 seconds
                if agent.initialized:
                    break
                await asyncio.sleep(1)
            else:
                raise HTTPException(status_code=503, detail="AI Agent is not available.")
        
        response = await agent.chat(chat_message.message, user_id=current_user.id)
        return {"response": response}
    except HTTPException as e:
        # Re-raise HTTPException to preserve status code and detail
        raise e
    except Exception as e:
        logger.error(f"An unexpected error occurred in chat_endpoint: {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="An internal server error occurred.")
