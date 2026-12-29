from sqlalchemy import select

from app.database.connection import Base, SessionLocal, engine
from app.database.models import Task


def create_tables():
    Base.metadata.create_all(bind=engine)


# def add_sample_data():
#     with SessionLocal() as session:
#         organization = Organization(name="Taskhub Api")
#         user = User(
#             username = "Admin",
#             organization = organization
#         )
#         task = Task(
#             title = "learn sqlalchemy",
#             completed = False,
#             user = user
#         )
#         session.add(organization)
#         session.add(user)
#         session.add(task)
#         session.commit()
#         print("Sample data inserted successfully.")

# def get_data():
#     with SessionLocal() as session:
#         statement = select(Task)
#         tasks = session.scalars(statement).all()
#         for task in tasks:
#             print(
#                 task.id,
#                 task.title,
#                 task.completed,
#                 task.user,
#                 task.user.organization
#             )


def create_task(title: str):
    with SessionLocal() as session:
        task = Task(title=title, user_id=1)

        session.add(task)
        session.commit()
        session.refresh(task)
        return task.id


def read_task(task_id: int):
    with SessionLocal() as session:
        statement = select(Task).where(Task.id == task_id)
        task = session.scalars(statement).first()
        return task


def update_task(title: str, task_id: int):
    with SessionLocal() as session:
        task = session.get(Task, task_id)
        if task is None:
            return False
        task.title = title

        session.commit()
        return True


def delete_task(task_id: int):
    with SessionLocal() as session:
        task = session.get(Task, task_id)
        if task is None:
            return False
        session.delete(task)
        session.commit()
        return True


def main():
    create_task(title="Learning APIs")
    read_task(task_id=1)
    update_task(title="Learing DSA", task_id=1)
    delete_task(task_id=1)


if __name__ == "__main__":
    create_tables()
    main()
