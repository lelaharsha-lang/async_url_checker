from fastapi import APIRouter, HTTPException, status

from app.schemas.task import TaskRead, TaskResponse, TaskUpdate

router = APIRouter()

task_store = []


@router.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(data: TaskRead):
    new_task = {"id": len(task_store) + 1, **data.model_dump(), "user": "admin"}
    task_store.append(new_task)
    return new_task


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    for task in task_store:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found.")


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, updates: TaskUpdate):
    for task in task_store:
        if task["id"] == task_id:
            changes = updates.model_dump(exclude_unset=True)
            for field, value in changes.items():
                if value is None and field != "description":
                    raise HTTPException(
                        status_code=422, detail=f"{field} cannot be null"
                    )
            task.update(changes)
            return task
    raise HTTPException(status_code=404, detail="task not found")
