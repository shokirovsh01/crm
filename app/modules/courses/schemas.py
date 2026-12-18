from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class CourseCreate(BaseModel):
    name: str
    price: float = Field(ge=0, allow_inf_nan=False)


class CourseUpdate(BaseModel):
    name: str | None = None
    price: float | None = Field(default=None, ge=0, allow_inf_nan=False)


class CourseOut(BaseModel):
    id: int
    name: str
    price: float

    model_config = ConfigDict(from_attributes=True)


class GroupCreate(BaseModel):
    title: str
    course_id: int
    description: str | None = None
    status: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    classroom: str | None = None


class GroupUpdate(BaseModel):
    title: str | None = None
    course_id: int | None = None
    description: str | None = None
    status: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    classroom: str | None = None


class GroupOut(BaseModel):
    id: int
    title: str
    course_id: int
    description: str | None = None
    status: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    classroom: str | None = None

    model_config = ConfigDict(from_attributes=True)


class MentorEnrollmentCreate(BaseModel):
    mentor_id: int
    group_id: int


class MentorEnrollmentOut(BaseModel):
    id: int
    mentor_id: int
    group_id: int

    model_config = ConfigDict(from_attributes=True)


class StudentEnrollmentCreate(BaseModel):
    student_id: int
    group_id: int


class StudentEnrollmentOut(BaseModel):
    id: int
    student_id: int
    group_id: int
    cr_at: datetime

    model_config = ConfigDict(from_attributes=True)
