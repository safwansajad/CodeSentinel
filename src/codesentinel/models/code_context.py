from pydantic import BaseModel, Field


class CodeContext(BaseModel):
    imports: list[str] = Field(default_factory=list)
    classes: list[str] = Field(default_factory=list)
    functions: list[str] = Field(default_factory=list)
    async_functions: list[str] = Field(default_factory=list)
    decorators: list[str] = Field(default_factory=list)