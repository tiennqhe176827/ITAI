# schemas/StudentDTO/CourseInClassDTO.py
from datetime import datetime
from pydantic import BaseModel


class Course(BaseModel):
    CourseID: int
    CourseName: str
    Description: str | None = None
    CreatedAt: datetime | None = None

    # Pydantic v2: đặt model_config trên lớp để cho phép from attributes (ORM)
    model_config = {"from_attributes": True}


class ClassInCourse(BaseModel):
    AssignedAt: datetime | None = None
    # tên trường phải trùng với relationship trong models.ClassCourses => "Courses_"
    Courses_: Course

    model_config = {"from_attributes": True}
