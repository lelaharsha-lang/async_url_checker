import pytest
from pydantic import ValidationError

from app.schemas.task import TaskRead, TaskUpdate


def test_valid_task():
    task = TaskRead(title="learn fastapi")

    assert task.title == "learn fastapi"
    assert task.is_completed is False


@pytest.mark.parametrize("invalid_task", ["", "hi", "x" * 100])
def test_invalid_task(invalid_task):
    with pytest.raises(ValidationError):
        TaskRead(title=invalid_task)


def task_creation_test():
    task = TaskRead(title="hello")

    assert task.description is None


def task_update_check():
    update = TaskUpdate(is_completed=True)
    task = update.model_dump(exclude_unset=True)
    assert task["is_completed"] is True


def task_description_update():
    update = TaskUpdate(description=None)
    task = update.model_dump(exclude_unset=True)
    assert task["description"] is None
