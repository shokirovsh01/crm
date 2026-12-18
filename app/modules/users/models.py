from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.shared.database import Base


class Role(Base):
    __tablename__ = "role"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)

    user_roles = relationship("UserRole", back_populates="role_obj", cascade="all, delete-orphan")


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String(20), unique=True, nullable=False)
    password = Column(String(255), nullable=False)

    user_roles = relationship("UserRole", back_populates="user_obj", cascade="all, delete-orphan")
    profile = relationship("Profile", back_populates="user_obj", uselist=False, cascade="all, delete-orphan")
    mentor_enrollments = relationship("MentorEnrollment", back_populates="mentor", cascade="all, delete-orphan")
    student_enrollments = relationship("StudentEnrollment", back_populates="student", cascade="all, delete-orphan")
    grades = relationship("Grade", back_populates="student_obj", cascade="all, delete-orphan")
    attendances = relationship("Attendance", back_populates="student_obj", cascade="all, delete-orphan")


class UserRole(Base):
    __tablename__ = "user_role"

    id = Column(Integer, primary_key=True, index=True)
    user = Column(Integer, ForeignKey("user.id", ondelete="CASCADE"), nullable=False)
    role = Column(Integer, ForeignKey("role.id", ondelete="CASCADE"), nullable=False)

    user_obj = relationship("User", back_populates="user_roles")
    role_obj = relationship("Role", back_populates="user_roles")


class Profile(Base):
    __tablename__ = "profile"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.id", ondelete="CASCADE"), unique=True, nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    status = Column(String(50), nullable=True)
    avatar = Column(String(255), nullable=True)
    birth_date = Column(Date, nullable=True)
    adress = Column(String(255), nullable=True)

    user_obj = relationship("User", back_populates="profile")
