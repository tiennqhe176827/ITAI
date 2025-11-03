#classStudentDTO file
from datetime import datetime

from pydantic import BaseModel, Field


class ClassDTO(BaseModel):
    ClassName: str

    model_config = {"from_attributes": True}


class ClassStudentDTO(BaseModel):
    class_: ClassDTO = Field(alias="Classes_")  # map relationship
    JoinedAt: datetime
    Status: int
    ClassID: int
    model_config = {"from_attributes": True}
