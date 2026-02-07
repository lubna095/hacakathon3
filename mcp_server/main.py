import asyncio
import json
import logging
from mcp.server.fastmcp import FastMCP
import httpx
import os
from datetime import datetime, timedelta
# import load dotenv from dotenv
# --- Authentication State ---
access_token: str | None = None
token_expires: datetime | None = None

# Configure logging for the MCP Server
logging.basicConfig(level=logging.INFO, format='[MCP_SERVER] %(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# 1. FastMCP instance banayein
mcp = FastMCP("TodoManager")

BACKEND_URL = "http://localhost:8000/api/v1"
AUTH_URL = f"{BACKEND_URL}/auth/login-json"

async def authenticate():
    """Logs in to the backend to get or refresh an access token."""
    global access_token, token_expires
    
    # If token exists and is not expiring soon, do nothing
    if access_token and token_expires and token_expires > datetime.utcnow() + timedelta(minutes=1):
        logger.info("Using existing access token.")
        return

    logger.info("Authenticating with backend...")
    # Get credentials from environment variables or use defaults
    username = os.environ.get("BACKEND_USER", "test@example.com")
    password = os.environ.get("BACKEND_PASSWORD", "testpassword")

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(AUTH_URL, json={"username": username, "password": password})
            response.raise_for_status()
            token_data = response.json()
            
            access_token = token_data["access_token"]
            # Assuming token is valid for 1 hour
            token_expires = datetime.utcnow() + timedelta(hours=1) 
            logger.info("Successfully authenticated and got new access token.")

    except httpx.HTTPStatusError as e:
        logger.error(f"Authentication failed: {e.response.status_code} - {e.response.text}")
        access_token = None
        token_expires = None
    except Exception as e:
        logger.error(f"An unexpected error occurred during authentication: {e}")
        access_token = None
        token_expires = None

# 2. Tool define karein
@mcp.tool()
async def manage_tasks(action: str, title: str = None, task_id: str = None, status: bool = None, user_id: str = None) -> str:
    """
    Manage tasks: 'add', 'list', 'delete', or 'update'.
    Requires a user_id to specify which user's tasks to manage.
    For 'update', you can change the 'title' and/or 'status'.
    """
    logger.info(f"Received manage_tasks call: action={action}, title={title}, task_id={task_id}, status={status}, user_id={user_id}")
    
    await authenticate()
    if not access_token:
        return "Error: Could not authenticate with the backend. Please check MCP server logs."

    if not user_id:
        return "Error: user_id is required to manage tasks."

    headers = {"Authorization": f"Bearer {access_token}"}
    tasks_url = f"{BACKEND_URL}/tasks/"
    
    try:
        async with httpx.AsyncClient() as client:
            # LIST
            if action == "list":
                params = {"user_id": user_id}
                response = await client.get(tasks_url, headers=headers, params=params)
                response.raise_for_status()
                return f"Tasks: {response.text}"
            
            # ADD
            elif action == "add" and title:
                json_payload = {"title": title, "user_id": user_id}
                response = await client.post(tasks_url, json=json_payload, headers=headers)
                response.raise_for_status()
                return "✅ Task successfully added!"
                
            # DELETE
            elif action == "delete":
                params = {"user_id": user_id}
                if task_id:
                    params["task_id"] = str(task_id)
                elif title:
                    params["title"] = title
                else:
                    return "Error: For delete action, please provide a 'task_id' or 'title'."

                response = await client.delete(tasks_url, headers=headers, params=params)
                response.raise_for_status()
                response_json = response.json()
                return response_json.get("message", "Task deleted successfully.")
                
            # UPDATE
            elif action == "update" and task_id:
                update_data = {}
                if title:
                    update_data["title"] = title
                if status is not None:
                    update_data["status"] = status
                
                if not update_data:
                    return "Error: For update action, please provide a new 'title' or 'status'."

                params = {"user_id": user_id}
                response = await client.put(f"{tasks_url}{task_id}", json=update_data, headers=headers, params=params)
                response.raise_for_status()
                return f"🔄 Task {task_id} updated."
        
        return f"Invalid action or missing parameters for manage_tasks: action={action}"
    except httpx.HTTPStatusError as e:
        error_details = f"HTTP error during manage_tasks: {e.response.status_code} - {e.response.text}"
        logger.error(error_details, exc_info=True)
        print(f"MCP SERVER ERROR: {error_details}")
        return f"Error: Backend responded with {e.response.status_code}"
    except httpx.RequestError as e:
        logger.error(f"Request error during manage_tasks: {e}", exc_info=True)
        return f"Error: Could not connect to backend: {e}"
    except Exception as e:
        logger.error(f"An unexpected error occurred in manage_tasks: {e}", exc_info=True)
        return f"Error: An unexpected error occurred: {e}"

if __name__ == "__main__":
    logger.info("MCP Server starting via mcp.run()")
    try:
        # It's good practice to authenticate on startup
        asyncio.run(authenticate())
        mcp.run()
    except Exception as e:
        logger.critical(f"MCP Server crashed with a critical error: {e}", exc_info=True)
    logger.info("MCP Server shut down.")