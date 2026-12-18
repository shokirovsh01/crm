from sqlalchemy import Boolean, Column, Date, ForeignKey, Integer, String, Text, Time
from sqlalchemy.orm import relationship

from app.shared.database import Base


class Week(Base):
    __tablename__ = "week"

    id = Column(Integer, primary_key=True, index=True)
    group_id = Column(Integer, ForeignKey("group.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(100), nullable=False)

    group = relationship("Group", back_populates="weeks")
    days = relationship("Day", back_populates="week", cascade="all, delete-orphan")


class Day(Base):
    __tablename__ = "day"

    id = Column(Integer, primary_key=True, index=True)
    week_id = Column(Integer, ForeignKey("week.id", ondelete="CASCADE"), nullable=False)
    data = Column(Date, nullable=False)
    type = Column(String(50), nullable=True)

    week = relationship("Week", back_populates="days")
    grades = relationship("Grade", back_populates="day", cascade="all, delete-orphan")
    attendances = relationship("Attendance", back_populates="day_obj", cascade="all, delete-orphan")
    time_tables = relationship("TimeTable", back_populates="day_obj", cascade="all, delete-orphan")


class Grade(Base):
    __tablename__ = "grade"

    id = Column(Integer, primary_key=True, index=True)
    student = Column(Integer, ForeignKey("user.id", ondelete="CASCADE"), nullable=False)
    day_id = Column(Integer, ForeignKey("day.id", ondelete="CASCADE"), nullable=False)
    score = Column(Integer, nullable=False)

    student_obj = relationship("User", back_populates="grades")
    day = relationship("Day", back_populates="grades")


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    student = Column(Integer, ForeignKey("user.id", ondelete="CASCADE"), nullable=False)
    day = Column(Integer, ForeignKey("day.id", ondelete="CASCADE"), nullable=False)
    exists = Column(Boolean, default=True, nullable=False)
    late = Column(Boolean, default=False, nullable=False)
    comment = Column(Text, nullable=True)

    student_obj = relationship("User", back_populates="attendances")
    day_obj = relationship("Day", back_populates="attendances")


class TimeTable(Base):
    __tablename__ = "time_table"

    id = Column(Integer, primary_key=True, index=True)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    type = Column(String(50), nullable=True)
    day = Column(Integer, ForeignKey("day.id", ondelete="CASCADE"), nullable=False)
    group = Column(Integer, ForeignKey("group.id", ondelete="CASCADE"), nullable=False)

    day_obj = relationship("Day", back_populates="time_tables")
    group_obj = relationship("Group", back_populates="time_tables")
