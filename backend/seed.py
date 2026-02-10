from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas, crud

# Veritabanı tablolarını oluştur (Eğer yoksa)
models.Base.metadata.create_all(bind=engine)

def init_db():
    db = SessionLocal()
    
    # Mevcut kursları kontrol et
    if db.query(models.Course).first():
        print("Veritabanı zaten dolu, seed işlemi atlanıyor.")
        db.close()
        return

    print("Veritabanı örnek verilerle dolduruluyor...")

    # DİGEM Kursları - Genişletilmiş Liste
    courses = [
        # Programlama & Yazılım Geliştirme
        schemas.CourseCreate(
            title="Python Başlangıç", 
            description="Python programlamaya giriş, temel veri yapıları ve algoritmalar.", 
            skills_taught=["Python", "Programlama Temelleri", "Algoritma"]
        ),
        schemas.CourseCreate(
            title="İleri Seviye Python", 
            description="OOP, dekoratörler, jeneratörler ve async programlama.", 
            skills_taught=["Python", "OOP", "Async Programming", "Design Patterns"]
        ),
        schemas.CourseCreate(
            title="Java Programlama", 
            description="Java ile nesne yönelimli programlama ve enterprise uygulamalar.", 
            skills_taught=["Java", "OOP", "Spring Framework", "Maven"]
        ),
        schemas.CourseCreate(
            title="C# ve .NET Geliştirme", 
            description="C# dili ve .NET framework ile uygulama geliştirme.", 
            skills_taught=["C#", ".NET", "ASP.NET", "Entity Framework"]
        ),
        schemas.CourseCreate(
            title="JavaScript Modern Programlama", 
            description="ES6+, async/await, modüler programlama ve best practices.", 
            skills_taught=["JavaScript", "ES6", "Async/Await", "Modüler Programlama"]
        ),
        schemas.CourseCreate(
            title="TypeScript Temelleri", 
            description="TypeScript ile tip güvenli JavaScript geliştirme.", 
            skills_taught=["TypeScript", "JavaScript", "Type Safety", "Interfaces"]
        ),
        
        # Web Geliştirme
        schemas.CourseCreate(
            title="Web Geliştirme (Frontend)", 
            description="HTML, CSS ve JavaScript ile modern web siteleri yapımı.", 
            skills_taught=["HTML", "CSS", "JavaScript", "Responsive Design"]
        ),
        schemas.CourseCreate(
            title="React ile Modern Web Uygulamaları", 
            description="React, hooks, state management ve component tasarımı.", 
            skills_taught=["React", "JavaScript", "Redux", "React Hooks", "Component Design"]
        ),
        schemas.CourseCreate(
            title="Vue.js Framework", 
            description="Vue.js ile interaktif kullanıcı arayüzleri geliştirme.", 
            skills_taught=["Vue.js", "JavaScript", "Vuex", "Vue Router"]
        ),
        schemas.CourseCreate(
            title="Angular Framework", 
            description="Angular ile enterprise seviye SPA uygulamaları.", 
            skills_taught=["Angular", "TypeScript", "RxJS", "NgRx"]
        ),
        schemas.CourseCreate(
            title="Node.js Backend Geliştirme", 
            description="Node.js ve Express ile RESTful API geliştirme.", 
            skills_taught=["Node.js", "Express", "REST API", "MongoDB"]
        ),
        schemas.CourseCreate(
            title="Full Stack Web Geliştirme", 
            description="MERN/MEAN stack ile tam kapsamlı web uygulamaları.", 
            skills_taught=["React", "Node.js", "MongoDB", "Express", "Full Stack"]
        ),
        
        # Veri Bilimi & Yapay Zeka
        schemas.CourseCreate(
            title="Veri Bilimi 101", 
            description="Veri bilimi ve analitiğine giriş, temel kavramlar.", 
            skills_taught=["Python", "Pandas", "Veri Analizi", "NumPy"]
        ),
        schemas.CourseCreate(
            title="Makine Öğrenmesi Temelleri", 
            description="Supervised ve unsupervised learning algoritmaları.", 
            skills_taught=["Python", "Scikit-learn", "Makine Öğrenmesi", "İstatistik"]
        ),
        schemas.CourseCreate(
            title="Derin Öğrenme ve Yapay Sinir Ağları", 
            description="TensorFlow ve Keras ile derin öğrenme modelleri.", 
            skills_taught=["Python", "TensorFlow", "Keras", "Deep Learning", "Neural Networks"]
        ),
        schemas.CourseCreate(
            title="Doğal Dil İşleme (NLP)", 
            description="Metin analizi, sentiment analysis ve dil modelleri.", 
            skills_taught=["Python", "NLP", "NLTK", "spaCy", "Transformers"]
        ),
        schemas.CourseCreate(
            title="Bilgisayarlı Görü", 
            description="Görüntü işleme, nesne tanıma ve OpenCV.", 
            skills_taught=["Python", "OpenCV", "Computer Vision", "CNN"]
        ),
        schemas.CourseCreate(
            title="Veri Görselleştirme", 
            description="Matplotlib, Seaborn ve Plotly ile veri görselleştirme.", 
            skills_taught=["Python", "Matplotlib", "Seaborn", "Plotly", "Data Visualization"]
        ),
        
        # Veritabanı & Veri Yönetimi
        schemas.CourseCreate(
            title="SQL ve İlişkisel Veritabanları", 
            description="SQL sorguları, veritabanı tasarımı ve optimizasyon.", 
            skills_taught=["SQL", "PostgreSQL", "MySQL", "Database Design"]
        ),
        schemas.CourseCreate(
            title="NoSQL Veritabanları", 
            description="MongoDB, Redis ve Cassandra ile NoSQL çözümleri.", 
            skills_taught=["MongoDB", "Redis", "NoSQL", "Document DB"]
        ),
        schemas.CourseCreate(
            title="Big Data ve Hadoop", 
            description="Büyük veri işleme, Hadoop ekosistemi ve Spark.", 
            skills_taught=["Hadoop", "Spark", "Big Data", "MapReduce"]
        ),
        
        # Mobil Uygulama Geliştirme
        schemas.CourseCreate(
            title="Android Uygulama Geliştirme", 
            description="Kotlin ile native Android uygulamaları.", 
            skills_taught=["Kotlin", "Android", "Android Studio", "Mobile Development"]
        ),
        schemas.CourseCreate(
            title="iOS Uygulama Geliştirme", 
            description="Swift ile native iOS uygulamaları.", 
            skills_taught=["Swift", "iOS", "Xcode", "UIKit", "SwiftUI"]
        ),
        schemas.CourseCreate(
            title="React Native ile Mobil Geliştirme", 
            description="Cross-platform mobil uygulamalar.", 
            skills_taught=["React Native", "JavaScript", "Mobile Development", "Cross-Platform"]
        ),
        schemas.CourseCreate(
            title="Flutter ile Uygulama Geliştirme", 
            description="Dart ve Flutter ile cross-platform uygulamalar.", 
            skills_taught=["Flutter", "Dart", "Mobile Development", "Cross-Platform"]
        ),
        
        # Cloud & DevOps
        schemas.CourseCreate(
            title="AWS Cloud Temelleri", 
            description="Amazon Web Services ile cloud computing.", 
            skills_taught=["AWS", "Cloud Computing", "EC2", "S3", "Lambda"]
        ),
        schemas.CourseCreate(
            title="Azure Cloud Platform", 
            description="Microsoft Azure ile cloud çözümleri.", 
            skills_taught=["Azure", "Cloud Computing", "Azure Functions", "Azure DevOps"]
        ),
        schemas.CourseCreate(
            title="Docker ve Containerization", 
            description="Docker ile uygulama konteynerizasyonu.", 
            skills_taught=["Docker", "Containerization", "Docker Compose", "DevOps"]
        ),
        schemas.CourseCreate(
            title="Kubernetes Orchestration", 
            description="Kubernetes ile container orkestrasyon.", 
            skills_taught=["Kubernetes", "Docker", "Container Orchestration", "DevOps"]
        ),
        schemas.CourseCreate(
            title="CI/CD ve DevOps Pratikleri", 
            description="Jenkins, GitLab CI ve otomatik deployment.", 
            skills_taught=["CI/CD", "Jenkins", "GitLab", "DevOps", "Automation"]
        ),
        
        # Siber Güvenlik
        schemas.CourseCreate(
            title="Siber Güvenlik Temelleri", 
            description="Ağ güvenliği, şifreleme ve güvenlik protokolleri.", 
            skills_taught=["Cybersecurity", "Network Security", "Encryption", "Security Protocols"]
        ),
        schemas.CourseCreate(
            title="Etik Hacking ve Penetrasyon Testi", 
            description="Güvenlik açıkları tespiti ve penetrasyon testleri.", 
            skills_taught=["Ethical Hacking", "Penetration Testing", "Kali Linux", "Security"]
        ),
        schemas.CourseCreate(
            title="Web Uygulama Güvenliği", 
            description="OWASP Top 10 ve web güvenlik açıkları.", 
            skills_taught=["Web Security", "OWASP", "SQL Injection", "XSS"]
        ),
        
        # UI/UX & Tasarım
        schemas.CourseCreate(
            title="UI/UX Tasarım Temelleri", 
            description="Kullanıcı deneyimi ve arayüz tasarımı prensipleri.", 
            skills_taught=["UI Design", "UX Design", "Figma", "User Research"]
        ),
        schemas.CourseCreate(
            title="Figma ile Tasarım", 
            description="Figma ile profesyonel arayüz tasarımı.", 
            skills_taught=["Figma", "UI Design", "Prototyping", "Design Systems"]
        ),
        schemas.CourseCreate(
            title="Adobe XD ile Prototipleme", 
            description="Adobe XD ile interaktif prototipler.", 
            skills_taught=["Adobe XD", "UI Design", "Prototyping", "User Testing"]
        ),
        
        # Diğer Teknolojiler
        schemas.CourseCreate(
            title="Blockchain ve Kripto", 
            description="Blockchain teknolojisi ve akıllı kontratlar.", 
            skills_taught=["Blockchain", "Solidity", "Smart Contracts", "Ethereum"]
        ),
        schemas.CourseCreate(
            title="IoT (Nesnelerin İnterneti)", 
            description="IoT cihazları ve sensör programlama.", 
            skills_taught=["IoT", "Arduino", "Raspberry Pi", "Sensor Programming"]
        ),
        schemas.CourseCreate(
            title="Oyun Geliştirme Unity", 
            description="Unity game engine ile 2D/3D oyun geliştirme.", 
            skills_taught=["Unity", "C#", "Game Development", "3D Modeling"]
        ),
        schemas.CourseCreate(
            title="Git ve Versiyon Kontrolü", 
            description="Git ile versiyon kontrolü ve takım çalışması.", 
            skills_taught=["Git", "GitHub", "Version Control", "Collaboration"]
        ),
        schemas.CourseCreate(
            title="Agile ve Scrum Metodolojileri", 
            description="Çevik yazılım geliştirme ve proje yönetimi.", 
            skills_taught=["Agile", "Scrum", "Project Management", "Kanban"]
        ),
    ]

    for course in courses:
        crud.create_course(db, course)
        print(f"Kurs Eklendi: {course.title}")

    # Meslekler - Genişletilmiş Liste
    professions = [
        # Yazılım Geliştirme
        schemas.ProfessionCreate(
            title="Full Stack Geliştirici", 
            description="Hem frontend hem backend geliştiren yazılımcı.", 
            required_skills=["JavaScript", "Python", "React", "Node.js", "SQL", "Git"]
        ),
        schemas.ProfessionCreate(
            title="Frontend Geliştirici", 
            description="Kullanıcı arayüzü ve deneyimi geliştiren uzman.", 
            required_skills=["HTML", "CSS", "JavaScript", "React", "UI/UX", "Responsive Design"]
        ),
        schemas.ProfessionCreate(
            title="Backend Geliştirici", 
            description="Sunucu tarafı mantık ve API geliştiren yazılımcı.", 
            required_skills=["Python", "Node.js", "SQL", "REST API", "Database Design"]
        ),
        schemas.ProfessionCreate(
            title="Mobile Uygulama Geliştiricisi", 
            description="iOS ve Android uygulamaları geliştiren uzman.", 
            required_skills=["Swift", "Kotlin", "React Native", "Mobile Development", "UI Design"]
        ),
        schemas.ProfessionCreate(
            title="Java Geliştirici", 
            description="Java ve Spring framework ile enterprise uygulamalar geliştiren uzman.", 
            required_skills=["Java", "Spring Framework", "SQL", "Maven", "OOP"]
        ),
        schemas.ProfessionCreate(
            title=".NET Geliştirici", 
            description="C# ve .NET ile Windows ve web uygulamaları geliştiren uzman.", 
            required_skills=["C#", ".NET", "ASP.NET", "SQL Server", "Azure"]
        ),
        
        # Veri & AI
        schemas.ProfessionCreate(
            title="Veri Bilimci", 
            description="Verileri analiz ederek içgörü çıkaran uzman.", 
            required_skills=["Python", "İstatistik", "Makine Öğrenmesi", "Pandas", "SQL", "Data Visualization"]
        ),
        schemas.ProfessionCreate(
            title="Makine Öğrenmesi Mühendisi", 
            description="ML modelleri geliştiren ve deploy eden uzman.", 
            required_skills=["Python", "Scikit-learn", "TensorFlow", "Deep Learning", "MLOps"]
        ),
        schemas.ProfessionCreate(
            title="Yapay Zeka Uzmanı", 
            description="AI çözümleri ve derin öğrenme modelleri geliştiren uzman.", 
            required_skills=["Python", "Deep Learning", "TensorFlow", "PyTorch", "Neural Networks"]
        ),
        schemas.ProfessionCreate(
            title="Veri Analisti", 
            description="Veri analizi ve raporlama yapan uzman.", 
            required_skills=["SQL", "Python", "Excel", "Data Visualization", "Statistics"]
        ),
        schemas.ProfessionCreate(
            title="Veri Mühendisi", 
            description="Veri pipeline'ları ve ETL süreçleri geliştiren uzman.", 
            required_skills=["Python", "SQL", "Spark", "Hadoop", "ETL", "Big Data"]
        ),
        schemas.ProfessionCreate(
            title="NLP Uzmanı", 
            description="Doğal dil işleme ve metin analizi yapan uzman.", 
            required_skills=["Python", "NLP", "NLTK", "Transformers", "Deep Learning"]
        ),
        schemas.ProfessionCreate(
            title="Computer Vision Uzmanı", 
            description="Görüntü işleme ve bilgisayarlı görü çözümleri geliştiren uzman.", 
            required_skills=["Python", "OpenCV", "Computer Vision", "Deep Learning", "CNN"]
        ),
        
        # DevOps & Cloud
        schemas.ProfessionCreate(
            title="DevOps Mühendisi", 
            description="CI/CD, otomasyon ve altyapı yönetimi uzmanı.", 
            required_skills=["Docker", "Kubernetes", "CI/CD", "Jenkins", "AWS", "Linux"]
        ),
        schemas.ProfessionCreate(
            title="Cloud Mimarı", 
            description="Cloud altyapısı tasarlayan ve yöneten uzman.", 
            required_skills=["AWS", "Azure", "Cloud Computing", "Kubernetes", "Terraform"]
        ),
        schemas.ProfessionCreate(
            title="Site Reliability Engineer (SRE)", 
            description="Sistem güvenilirliği ve performans optimizasyonu uzmanı.", 
            required_skills=["Linux", "Python", "Kubernetes", "Monitoring", "DevOps"]
        ),
        
        # Güvenlik
        schemas.ProfessionCreate(
            title="Siber Güvenlik Uzmanı", 
            description="Sistem ve ağ güvenliği sağlayan uzman.", 
            required_skills=["Cybersecurity", "Network Security", "Penetration Testing", "Security Protocols"]
        ),
        schemas.ProfessionCreate(
            title="Penetrasyon Test Uzmanı", 
            description="Güvenlik açıkları tespit eden ve test eden uzman.", 
            required_skills=["Ethical Hacking", "Penetration Testing", "Kali Linux", "OWASP"]
        ),
        schemas.ProfessionCreate(
            title="Güvenlik Analisti", 
            description="Güvenlik olaylarını analiz eden ve yanıt veren uzman.", 
            required_skills=["Cybersecurity", "SIEM", "Incident Response", "Threat Analysis"]
        ),
        
        # Tasarım
        schemas.ProfessionCreate(
            title="UI/UX Tasarımcı", 
            description="Kullanıcı arayüzü ve deneyimi tasarlayan uzman.", 
            required_skills=["UI Design", "UX Design", "Figma", "User Research", "Prototyping"]
        ),
        schemas.ProfessionCreate(
            title="Ürün Tasarımcısı", 
            description="Dijital ürünlerin tasarımını yapan uzman.", 
            required_skills=["UI/UX", "Figma", "User Research", "Design Thinking", "Prototyping"]
        ),
        schemas.ProfessionCreate(
            title="Grafik Tasarımcı", 
            description="Görsel içerik ve grafik tasarımı yapan uzman.", 
            required_skills=["Adobe Photoshop", "Illustrator", "Graphic Design", "Branding"]
        ),
        
        # Veritabanı
        schemas.ProfessionCreate(
            title="Veritabanı Yöneticisi (DBA)", 
            description="Veritabanı yönetimi ve optimizasyonu yapan uzman.", 
            required_skills=["SQL", "PostgreSQL", "MySQL", "Database Design", "Performance Tuning"]
        ),
        
        # Diğer
        schemas.ProfessionCreate(
            title="Blockchain Geliştirici", 
            description="Blockchain ve akıllı kontrat geliştiren uzman.", 
            required_skills=["Blockchain", "Solidity", "Smart Contracts", "Ethereum", "Web3"]
        ),
        schemas.ProfessionCreate(
            title="Oyun Geliştiricisi", 
            description="Video oyunları geliştiren uzman.", 
            required_skills=["Unity", "C#", "Game Development", "3D Modeling", "Game Design"]
        ),
        schemas.ProfessionCreate(
            title="IoT Geliştirici", 
            description="Nesnelerin interneti çözümleri geliştiren uzman.", 
            required_skills=["IoT", "Arduino", "Raspberry Pi", "Python", "Sensor Programming"]
        ),
        schemas.ProfessionCreate(
            title="Proje Yöneticisi (IT)", 
            description="Yazılım projelerini yöneten uzman.", 
            required_skills=["Agile", "Scrum", "Project Management", "Jira", "Communication"]
        ),
        schemas.ProfessionCreate(
            title="Scrum Master", 
            description="Agile/Scrum süreçlerini yöneten ve kolaylaştıran uzman.", 
            required_skills=["Scrum", "Agile", "Facilitation", "Team Management", "Kanban"]
        ),
        schemas.ProfessionCreate(
            title="Ürün Sahibi (Product Owner)", 
            description="Ürün vizyonunu belirleyen ve backlog yöneten uzman.", 
            required_skills=["Product Management", "Agile", "User Stories", "Prioritization", "Stakeholder Management"]
        ),
        schemas.ProfessionCreate(
            title="QA/Test Mühendisi", 
            description="Yazılım kalitesini test eden ve doğrulayan uzman.", 
            required_skills=["Testing", "Selenium", "Test Automation", "QA", "Bug Tracking"]
        ),
        schemas.ProfessionCreate(
            title="Teknik Yazar", 
            description="Teknik dokümantasyon ve kullanım kılavuzları yazan uzman.", 
            required_skills=["Technical Writing", "Documentation", "Communication", "API Documentation"]
        ),
    ]

    for profession in professions:
        crud.create_profession(db, profession)
        print(f"Meslek Eklendi: {profession.title}")

    db.close()
    print(f"\n✅ Seed işlemi tamamlandı!")
    print(f"📚 Toplam {len(courses)} kurs eklendi")
    print(f"💼 Toplam {len(professions)} meslek eklendi")

if __name__ == "__main__":
    init_db()
