from fastapi import FastAPI

from app.routers import health, tasks

app = FastAPI(
    title="Taskhub Api", description="A task management backend api", version="1.0.0"
)
app.include_router(health.router)
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])


@app.get("/")
def home():
    return {"message": "Welcome to TaskHub API"}
