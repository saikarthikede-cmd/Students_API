from pydantic import BaseModel
from typing import List

class StudentCreate(BaseModel):
    name: str
    email: str


class CourseCreate(BaseModel):
    title: str
    description: str


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class CourseResponse(BaseModel):
    id: int
    title: str

    class Config:
        orm_mode = True


class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    courses: List[CourseResponse]

    class Config:
        orm_mode = True
