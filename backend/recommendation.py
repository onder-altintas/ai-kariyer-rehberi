from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
from sqlalchemy.orm import Session
from models import Course, Profession
import models

def get_recommendations(db: Session, interests: list[str], current_skills: list[str]):
    # 1. Verileri Hazırla
    courses = db.query(Course).all()
    professions = db.query(Profession).all()

    if not courses and not professions:
        return {"recommended_courses": [], "recommended_professions": []}

    # Kullanıcı profilini metne dönüştür
    user_profile = " ".join(interests) + " " + " ".join(current_skills)

    # --- Kurs Önerileri ---
    course_descriptions = []
    for course in courses:
        # Kursun başlığı, açıklaması ve öğrettiği becerileri birleştir
        # skills_taught JSON olduğu için listeye çevirmemiz gerekebilir veya zaten listedir.
        skills = " ".join(course.skills_taught) if course.skills_taught else ""
        desc = f"{course.title} {course.description} {skills}"
        course_descriptions.append(desc)

    # TF-IDF Vektörleştirme (Kurslar)
    if course_descriptions:
        vectorizer = TfidfVectorizer()
        # Kullanıcı profili + tüm kurs tanımları
        all_texts = [user_profile] + course_descriptions
        tfidf_matrix = vectorizer.fit_transform(all_texts)

        # Kullanıcı (indeks 0) ile diğerleri (indeks 1..) arasındaki benzerlik
        cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])
        
        # Skorları al ve sırala
        sim_scores = list(enumerate(cosine_sim[0]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

        # En iyi 3 kursu seç
        recommended_course_indices = [i[0] for i in sim_scores if i[1] > 0.1][:3] # Eşik değer 0.1
        recommended_courses = [courses[i] for i in recommended_course_indices]
    else:
        recommended_courses = []

    # --- Meslek Önerileri ---
    profession_descriptions = []
    for profession in professions:
        skills = " ".join(profession.required_skills) if profession.required_skills else ""
        desc = f"{profession.title} {profession.description} {skills}"
        profession_descriptions.append(desc)

    # TF-IDF Vektörleştirme (Meslekler)
    if profession_descriptions:
        vectorizer_p = TfidfVectorizer()
        all_texts_p = [user_profile] + profession_descriptions
        tfidf_matrix_p = vectorizer_p.fit_transform(all_texts_p)

        cosine_sim_p = cosine_similarity(tfidf_matrix_p[0:1], tfidf_matrix_p[1:])
        sim_scores_p = list(enumerate(cosine_sim_p[0]))
        sim_scores_p = sorted(sim_scores_p, key=lambda x: x[1], reverse=True)

        recommended_prof_indices = [i[0] for i in sim_scores_p if i[1] > 0.1][:3]
        recommended_professions = [professions[i] for i in recommended_prof_indices]
    else:
        recommended_professions = []

    return {
        "recommended_courses": recommended_courses,
        "recommended_professions": recommended_professions
    }
