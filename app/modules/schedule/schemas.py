from datetime import date, time

from pydantic import BaseModel, ConfigDict, Field


class WeekCreate(BaseModel):
    group_id: int
    name: str


class WeekOut(BaseModel):
    id: int
    group_id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


class DayCreate(BaseModel):
    week_id: int
    data: date
    type: str | None = None


class DayOut(BaseModel):
    id: int
    week_id: int
    data: date
    type: str | None = None

    model_config = ConfigDict(from_attributes=True)


class TimeTableCreate(BaseModel):
    start_time: time
    end_time: time
    type: str | None = None
    day: int
    group: int


class TimeTableUpdate(BaseModel):
    start_time: time | None = None
    end_time: time | None = None
    type: str | None = None


class TimeTableOut(BaseModel):
    id: int
    start_time: time
    end_time: time
    type: str | None = None
    day: int
    group: int

    model_config = ConfigDict(from_attributes=True)


class AttendanceCreate(BaseModel):
    student: int
    day: int
    exists: bool = True
    late: bool = False
    comment: str | None = None


class AttendanceUpdate(BaseModel):
    exists: bool | None = None
    late: bool | None = None
    comment: str | None = None


class AttendanceOut(BaseModel):
    id: int
    student: int
    day: int
    exists: bool
    late: bool
    comment: str | None = None

    model_config = ConfigDict(from_attributes=True)


class GradeCreate(BaseModel):
    student: int
    day_id: int
    score: int = Field(ge=0, le=100)


class GradeUpdate(BaseModel):
    score: int = Field(ge=0, le=100)


class GradeOut(BaseModel):
    id: int
    student: int
    day_id: int
    score: int

    model_config = ConfigDict(from_attributes=True)
