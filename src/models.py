"""
SmartTimetableAI
Data Models
"""

from dataclasses import dataclass


@dataclass
class Faculty:
    faculty_id: str
    faculty_name: str
    designation: str
    department: str
    faculty_type: str
    morning_only: bool
    max_hours_day: int
    max_hours_week: int


@dataclass
class Subject:
    subject_code: str
    subject_name: str
    semester: str
    class_name: str
    faculty_id: str
    subject_type: str
    hours_per_week: int


@dataclass
class StudentClass:
    class_name: str
    semester: str
    strength: int
    room: str


@dataclass
class Classroom:
    room_id: str
    room_name: str
    room_type: str
    capacity: int