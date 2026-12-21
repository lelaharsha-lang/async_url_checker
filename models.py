from pydantic import BaseModel, Field, HttpUrl


class urlhealthchecker(BaseModel):
    url: HttpUrl


class checkResult(BaseModel):
    url: HttpUrl
    status_code: int | None = None
    is_online: bool
    error: str | None = None


class checkerconfig(BaseModel):
    timeout_seconds: float = Field(default=10.0, gt=0, lt=60)
    maximum_concurrency: float = Field(default=5, gt=0, le=50)
