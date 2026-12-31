from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Physical Engineering Agent",
    version="0.1.0",
    description="Research prototype; not certified for engineering decisions.",
)


class TaskRequest(BaseModel):
    task: str = Field(min_length=1, description="Engineering problem statement")


class TaskResponse(BaseModel):
    status: str
    message: str
    result: dict | None = None


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/solve", response_model=TaskResponse)
def solve(request: TaskRequest) -> TaskResponse:
    # Implement the competition-specific protocol only after validating
    # the official rules and starter materials.
    return TaskResponse(
        status="not_implemented",
        message="Task adapter is not connected yet. See project README.",
    )
