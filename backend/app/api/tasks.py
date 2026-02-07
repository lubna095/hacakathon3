
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session, select, func
from typing import List
import uuid
from uuid import UUID

from app.db import get_session
from app.models import Task, User, TaskCreate, TaskUpdate
from app.core.security import get_current_user

router = APIRouter()

# --- New Dependency to determine the operating user_id ---
async def get_user_id_for_operation(
    current_user: User = Depends(get_current_user),
    user_id: UUID | None = Query(None, description="Override user_id for service accounts")
) -> UUID:
    """
    Determines which user_id to operate on.
    If a user_id is provided via query parameter, it's used if the current_user
    is identified as a service account (e.g., the MCP server's user).
    Otherwise, defaults to the authenticated current_user.id.
    """
    # Assuming 'test@example.com' is our service account for the MCP server
    # This is a simplifying assumption for this task. A real application would use roles/permissions.
    if user_id and current_user.email == "test@example.com":
        return user_id
    
    # If not a service account, or no override user_id is provided, use the current authenticated user's ID
    return current_user.id

# --- Updated Endpoints ---

@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(
    *,
    session: Session = Depends(get_session),
    target_user_id: UUID = Depends(get_user_id_for_operation), # Use new dependency
    task: TaskCreate
):
    """
    Create a new task for the specified user (or current user if not overridden).
    """
    db_task = Task.model_validate(task, update={"user_id": target_user_id})
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@router.get("/", response_model=List[Task])
def read_tasks(
    *,
    session: Session = Depends(get_session),
    target_user_id: UUID = Depends(get_user_id_for_operation) # Use new dependency
):
    """
    Retrieve all tasks for the specified user (or current user if not overridden).
    """
    return session.exec(select(Task).where(Task.user_id == target_user_id)).all()

@router.put("/{task_id}", response_model=Task)
def update_task(
    *,
    session: Session = Depends(get_session),
    target_user_id: UUID = Depends(get_user_id_for_operation), # Use new dependency
    task_id: uuid.UUID,
    task: TaskUpdate
):
    """
    Update a task by its ID for the specified user.
    """
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    if db_task.user_id != target_user_id: # Check against target_user_id
        raise HTTPException(status_code=403, detail="Not authorized to update this task")
    
    task_data = task.model_dump(exclude_unset=True)
    for key, value in task_data.items():
        setattr(db_task, key, value)
        
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@router.delete("/", status_code=status.HTTP_200_OK)
def delete_task(
    *,
    session: Session = Depends(get_session),
    target_user_id: UUID = Depends(get_user_id_for_operation), # Use new dependency
    task_id: UUID | None = None,
    title: str | None = None
):
    """
    Delete a task, finding it either by its ID or by its title for the specified user.
    Title matching is case-insensitive and ignores leading/trailing spaces.
    """
    if not task_id and not title:
        raise HTTPException(status_code=400, detail="Either task_id or title must be provided for deletion")

    task_to_delete = None
    
    if task_id:
        # Find by ID for the target user
        statement = select(Task).where(Task.id == task_id).where(Task.user_id == target_user_id)
        task_to_delete = session.exec(statement).first()
    elif title:
        # Fuzzy find by title for the target user
        clean_title = title.strip().lower()
        statement = select(Task).where(func.lower(Task.title) == clean_title).where(Task.user_id == target_user_id)
        task_to_delete = session.exec(statement).first()

    if not task_to_delete:
        raise HTTPException(status_code=404, detail="Error: Task not found in your list.")

    try:
        session.delete(task_to_delete)
        session.commit()
        return {"message": "Task deleted successfully"}
    except Exception as e:
        session.rollback()
        print(f"Error during task deletion transaction: {e}")
        raise HTTPException(status_code=500, detail="A database error occurred while deleting the task.")
