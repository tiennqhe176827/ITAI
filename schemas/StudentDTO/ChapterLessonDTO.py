from pydantic import BaseModel
from datetime import datetime

class LessonDTO(BaseModel):
    LessonID: int
    LessonTitle: str

    model_config = {"from_attributes": True}


class ChapterDTO(BaseModel):
    ChapterID: int
    ChapterTitle: str
    Lessons: list[LessonDTO] = []

    model_config = {"from_attributes": True}
