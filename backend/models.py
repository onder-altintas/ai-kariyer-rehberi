from sqlalchemy import Column, Integer, String, JSON


from database import Base

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    interests = Column(JSON)  # İlgi alanlarını JSON olarak saklayacağız
    skills = Column(JSON)     # Becerileri JSON olarak saklayacağız
    goals = Column(JSON)      # Hedefleri JSON olarak saklayacağız

class Course(Base):
    __tablename__ = 'courses'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    skills_taught = Column(JSON) # Bu kursun öğrettiği beceriler

class Profession(Base):
    __tablename__ = 'professions'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    required_skills = Column(JSON) # Bu meslek için gereken beceriler
