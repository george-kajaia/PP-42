from sqlalchemy import String, ForeignKey, func, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import datetime


class Base(DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str] = mapped_column(String(50), nullable=False)


class Course(Base):
    __tablename__ = 'courses'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    lecturer_name: Mapped[str] = mapped_column(String(40), nullable=True)
    room_number: Mapped[str] = mapped_column(String(15), nullable=True)


class Enrollment(Base):
    __tablename__ = 'enrollments'

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey('students.id'), nullable=False)
    course_id: Mapped[int] = mapped_column(ForeignKey('courses.id'), nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now(), nullable=True)
    grade: Mapped[int] = mapped_column(Integer, nullable=True)