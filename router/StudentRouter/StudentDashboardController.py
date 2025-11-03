# StudentDashboardController.py
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from app import models
from app.Security import student_required
from app.dependencies import get_db
from app.models import ClassCourses
from schemas.StudentDTO import CourseInClassDTO
from schemas.StudentDTO.ChapterLessonDTO import ChapterDTO
from schemas.StudentDTO.ClassStudentDTO import ClassStudentDTO
from schemas.StudentDTO.CourseInClassDTO import ClassInCourse

router = APIRouter(prefix="/student", tags=["Student"])


# hàm này truy vấn ra lớp học của học sinh đang học
@router.get("/getAllClass", response_model=List[ClassStudentDTO])
def getClassByStudentId(studentId: int, db: Session = Depends(get_db),
                        user: models.Accounts = Depends(student_required)):
    class_students = (
        db.query(models.ClassStudents)
        .options(joinedload(models.ClassStudents.Classes_))
        .filter(models.ClassStudents.StudentID == studentId)
        .all()
    )
    if not class_students:
        raise HTTPException(status_code=404, detail="No classes found for this student")
    return class_students


@router.get("/getCourseInClass", response_model=list[ClassInCourse])
def getCourseInClassByClassId(classId: int, db: Session = Depends(get_db)):
    courseInClass = (db.query(models.ClassCourses)
                     .options(joinedload(models.ClassCourses.Courses_))
                     .filter(models.ClassCourses.ClassID == classId)
                     .all()
                     )
    if not courseInClass:
        raise HTTPException(status_code=404, detail="No courses found for this class")
    return courseInClass


@router.get("/getAllChapterWithLesson", response_model=list[ChapterDTO])
def get_all_chapters_with_lessons(courseID: int, db: Session = Depends(get_db)):
    chapters = (
        db.query(models.Chapters)
        .options(joinedload(models.Chapters.Lessons))
        .filter(models.Chapters.CourseID == courseID)
        .all()
    )

    if not chapters:
        raise HTTPException(status_code=404, detail="No chapters found")

    return chapters


from sqlalchemy import text
from fastapi.responses import JSONResponse


@router.get("/getLessonContents")
def get_lesson_contents(lessonID: int, db: Session = Depends(get_db)):
    """
    Lấy nội dung bài học (LessonContents) theo LessonID,
    trả về dạng cây phân cấp (cha - con).
    """

    # Truy vấn tất cả nội dung trong bài học
    sql = text("""
               SELECT ContentID,
                      LessonID,
                      ParentContentID,
                      ContentType,
                      Title,
                      Content,
                      OrderIndex,
                      Metadata,
                      Label,
                      CreatedAt
               FROM LessonContents
               WHERE LessonID = :lessonID
               ORDER BY OrderIndex
               """)
    rows = db.execute(sql, {"lessonID": lessonID}).fetchall()

    contents = [
        {
            "ContentID": r.ContentID,
            "LessonID": r.LessonID,
            "ParentContentID": r.ParentContentID,
            "ContentType": r.ContentType,
            "Title": r.Title,
            "Content": r.Content,
            "OrderIndex": r.OrderIndex,
            "Metadata": r.Metadata,
            "Label": r.Label,
            "CreatedAt": str(r.CreatedAt) if r.CreatedAt else None,
        }
        for r in rows
    ]

    def build_tree(contents, parent_id=None):
        nodes = [c for c in contents if c["ParentContentID"] == parent_id]
        for node in nodes:
            node["children"] = build_tree(contents, node["ContentID"])
        return sorted(nodes, key=lambda x: x["OrderIndex"] or 0)

    tree = build_tree(contents)
    if not tree:
        raise HTTPException(status_code=404, detail="No lesson contents found")
    return JSONResponse(content=tree)



