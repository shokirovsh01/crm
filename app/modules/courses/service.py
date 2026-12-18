from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.modules.courses import repository
from app.modules.courses.schemas import (
    CourseCreate,
    CourseUpdate,
    GroupCreate,
    GroupUpdate,
    MentorEnrollmentCreate,
    StudentEnrollmentCreate,
)
from app.modules.users.public import get_user_by_id


def list_courses(db: Session):
    return repository.get_all_courses(db)


def get_course(db: Session, course_id: int):
    course = repository.get_course_by_id(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Курс не найден")
    return course


def create_course(db: Session, data: CourseCreate):
    return repository.create_course(db, data)


def update_course(db: Session, course_id: int, data: CourseUpdate):
    course = get_course(db, course_id)
    return repository.update_course(db, course, data)


def remove_course(db: Session, course_id: int):
    course = get_course(db, course_id)
    repository.delete_course(db, course)
    return {"deleted": True}


def list_groups(db: Session):
    return repository.get_all_groups(db)


def get_group(db: Session, group_id: int):
    group = repository.get_group_by_id(db, group_id)
    if not group:
        raise HTTPException(status_code=404, detail="Группа не найдена")
    return group


def create_group(db: Session, data: GroupCreate):
    get_course(db, data.course_id)
    return repository.create_group(db, data)


def update_group(db: Session, group_id: int, data: GroupUpdate):
    group = get_group(db, group_id)
    if data.course_id is not None:
        get_course(db, data.course_id)
    return repository.update_group(db, group, data)


def remove_group(db: Session, group_id: int):
    group = get_group(db, group_id)
    repository.delete_group(db, group)
    return {"deleted": True}


def list_mentor_enrollments(db: Session):
    return repository.get_all_mentor_enrollments(db)


def create_mentor_enrollment(db: Session, data: MentorEnrollmentCreate):
    if not get_user_by_id(db, data.mentor_id):
        raise HTTPException(status_code=404, detail="Ментор не найден")
    get_group(db, data.group_id)
    return repository.create_mentor_enrollment(db, data)


def remove_mentor_enrollment(db: Session, item_id: int):
    item = repository.get_mentor_enrollment_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Запись не найдена")
    repository.delete_mentor_enrollment(db, item)
    return {"deleted": True}


def list_student_enrollments(db: Session):
    return repository.get_all_student_enrollments(db)


def create_student_enrollment(db: Session, data: StudentEnrollmentCreate):
    if not get_user_by_id(db, data.student_id):
        raise HTTPException(status_code=404, detail="Студент не найден")
    get_group(db, data.group_id)
    return repository.create_student_enrollment(db, data)


def remove_student_enrollment(db: Session, item_id: int):
    item = repository.get_student_enrollment_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Запись не найдена")
    repository.delete_student_enrollment(db, item)
    return {"deleted": True}
