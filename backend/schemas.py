from pydantic import BaseModel
from typing import List, Optional, Any

# Temel Şemalar
class UserBase(BaseModel):
    name: str
    email: str
    interests: List[str] = []
    skills: List[str] = []
    goals: List[str] = []

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    class Config:
        from_attributes = True

class CourseBase(BaseModel):
    title: str
    description: str
    skills_taught: List[str] = []

class CourseCreate(CourseBase):
    pass

class Course(CourseBase):
    id: int
    class Config:
        from_attributes = True

class ProfessionBase(BaseModel):
    title: str
    description: str
    required_skills: List[str] = []

class ProfessionCreate(ProfessionBase):
    pass

class Profession(ProfessionBase):
    id: int
    class Config:
        from_attributes = True

# --- Öneri Sistemi Şemaları ---
class RecommendationRequest(BaseModel):
    interests: List[str]
    current_skills: List[str] = []
    goals: List[str] = []

class RecommendationResponse(BaseModel):
    recommended_courses: List[Course]
    recommended_professions: List[Profession]
