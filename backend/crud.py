from sqlalchemy.orm import Session
from models import User, Course, Profession
import schemas

# Kullanıcı İşlemleri
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = User(
        name=user.name, 
        email=user.email, 
        interests=user.interests, 
        skills=user.skills, 
        goals=user.goals
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Kurs İşlemleri
def get_courses(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Course).offset(skip).limit(limit).all()

def create_course(db: Session, course: schemas.CourseCreate):
    db_course = Course(
        title=course.title, 
        description=course.description, 
        skills_taught=course.skills_taught
    )
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

# Meslek İşlemleri
def get_professions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Profession).offset(skip).limit(limit).all()

def create_profession(db: Session, profession: schemas.ProfessionCreate):
    db_profession = Profession(
        title=profession.title, 
        description=profession.description, 
        required_skills=profession.required_skills
    )
    db.add(db_profession)
    db.commit()
    db.refresh(db_profession)
    return db_profession
