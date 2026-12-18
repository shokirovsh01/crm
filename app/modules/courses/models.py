from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, Numeric, String, Text, func
from sqlalchemy.orm import relationship

from app.shared.database import Base


class Course(Base):
    __tablename__ = "course"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    price = Column(Numeric(12, 2), nullable=False)

    groups = relationship("Group", back_populates="course", cascade="all, delete-orphan")


class Group(Base):
    __tablename__ = "group"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    course_id = Column(Integer, ForeignKey("course.id", ondelete="CASCADE"), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    classroom = Column(String(100), nullable=True)

    course = relationship("Course", back_populates="groups")
    mentor_enrollments = relationship("MentorEnrollment", back_populates="group", cascade="all, delete-orphan")
    student_enrollments = relationship("StudentEnrollment", back_populates="group", cascade="all, delete-orphan")
    weeks = relationship("Week", back_populates="group", cascade="all, delete-orphan")
    time_tables = relationship("TimeTable", back_populates="group_obj", cascade="all, delete-orphan")


class MentorEnrollment(Base):
    __tablename__ = "mentor_enrollment"

    id = Column(Integer, primary_key=True, index=True)
    mentor_id = Column(Integer, ForeignKey("user.id", ondelete="CASCADE"), nullable=False)
    group_id = Column(Integer, ForeignKey("group.id", ondelete="CASCADE"), nullable=False)

    mentor = relationship("User", back_populates="mentor_enrollments")
    group = relationship("Group", back_populates="mentor_enrollments")


class StudentEnrollment(Base):
    __tablename__ = "student_enrollment"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("user.id", ondelete="CASCADE"), nullable=False)
    group_id = Column(Integer, ForeignKey("group.id", ondelete="CASCADE"), nullable=False)
    cr_at = Column(DateTime, server_default=func.now(), nullable=False)

    student = relationship("User", back_populates="student_enrollments")
    group = relationship("Group", back_populates="student_enrollments")
