from pydantic import BaseModel, Field


class TaskRead(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    description: str | None = Field(default=None, min_length=3, max_length=500)
    is_completed: bool = False


class TaskUpdate(BaseModel):
    title: str = Field(default=None, min_length=3, max_length=50)
    description: str | None = Field(default=None, min_length=3, max_length=500)
    is_completed: bool = Field(default=None)


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    is_completed: bool
