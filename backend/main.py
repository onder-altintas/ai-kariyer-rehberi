from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from models import Base, User, Course, Profession
from fastapi.middleware.cors import CORSMiddleware
import crud
import schemas

import os
from dotenv import load_dotenv

load_dotenv()

# Veritabanı yapılandırması (SQLite)
from database import engine, SessionLocal, Base

app = FastAPI(title="Yapay Zeka Kurs Öneri Sistemi")

# Veritabanı tablolarını oluştur
Base.metadata.create_all(bind=engine)

# CORS ayarları
allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Veritabanı oturumu almak için bağımlılık
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"mesaj": "Yapay Zeka Kurs Öneri Sistemi API'sine Hoşgeldiniz!"}

@app.get("/health")
def health_check():
    return {"durum": "aktif"}

# --- Kullanıcı (User) Endpoints ---
@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email adresi zaten kayıtlı")
    return crud.create_user(db=db, user=user)

@app.get("/users/", response_model=list[schemas.User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users

@app.get("/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="Kullanıcı bulunamadı")
    return db_user

# --- Kurs (Course) Endpoints ---
@app.post("/courses/", response_model=schemas.Course)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db=db, course=course)

@app.get("/courses/", response_model=list[schemas.Course])
def read_courses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_courses(db, skip=skip, limit=limit)

# --- Meslek (Profession) Endpoints ---
@app.post("/professions/", response_model=schemas.Profession)
def create_profession(profession: schemas.ProfessionCreate, db: Session = Depends(get_db)):
    return crud.create_profession(db=db, profession=profession)

@app.get("/professions/", response_model=list[schemas.Profession])
def read_professions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_professions(db, skip=skip, limit=limit)

# --- Öneri (Recommendation) Endpoint ---
@app.post("/recommend/", response_model=schemas.RecommendationResponse)
def get_recommendations_endpoint(request: schemas.RecommendationRequest, db: Session = Depends(get_db)):
    import recommendation
    return recommendation.get_recommendations(db, request.interests, request.current_skills)

