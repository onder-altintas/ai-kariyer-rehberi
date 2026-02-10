"""
Veritabanına örnek meslek ve kurs verilerini yükleyen script
Kullanım: python seed_data.py
"""

from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, Course, Profession
import crud
import schemas

def clear_data(db: Session):
    """Mevcut verileri temizle"""
    db.query(Course).delete()
    db.query(Profession).delete()
    db.commit()
    print("[OK] Mevcut veriler temizlendi")

def seed_courses(db: Session):
    """Kurs verilerini yükle"""
    courses_data = [
        {
            "title": "Python Programlama",
            "description": "Sıfırdan ileri seviyeye Python programlama dili eğitimi. Temel syntax, veri yapıları, fonksiyonlar ve nesne yönelimli programlama konularını kapsar.",
            "skills_taught": ["Python", "Programlama", "Algoritma", "Problem Çözme"]
        },
        {
            "title": "Veri Bilimi ve Analizi",
            "description": "Veri analizi, görselleştirme ve makine öğrenmesi temellerini öğrenin. Pandas, NumPy, Matplotlib ve Scikit-learn kütüphaneleri ile çalışma.",
            "skills_taught": ["Python", "Veri Analizi", "Pandas", "NumPy", "Matplotlib", "Makine Öğrenmesi"]
        },
        {
            "title": "Web Geliştirme (Frontend)",
            "description": "Modern web uygulamaları geliştirme. HTML, CSS, JavaScript, React ve responsive tasarım prensipleri.",
            "skills_taught": ["HTML", "CSS", "JavaScript", "React", "Web Tasarım", "Responsive Design"]
        },
        {
            "title": "Web Geliştirme (Backend)",
            "description": "Sunucu tarafı programlama, API geliştirme, veritabanı yönetimi. Node.js, Express, MongoDB ve RESTful API tasarımı.",
            "skills_taught": ["Node.js", "Express", "MongoDB", "API Geliştirme", "Veritabanı", "Backend"]
        },
        {
            "title": "Mobil Uygulama Geliştirme",
            "description": "React Native ile iOS ve Android platformları için mobil uygulama geliştirme. Cross-platform uygulama tasarımı ve yayınlama.",
            "skills_taught": ["React Native", "JavaScript", "Mobil Geliştirme", "iOS", "Android"]
        },
        {
            "title": "Yapay Zeka ve Derin Öğrenme",
            "description": "Yapay zeka ve derin öğrenme algoritmalarını öğrenin. TensorFlow, Keras ile sinir ağları, CNN, RNN uygulamaları.",
            "skills_taught": ["Python", "TensorFlow", "Keras", "Derin Öğrenme", "Yapay Zeka", "Sinir Ağları"]
        },
        {
            "title": "Siber Güvenlik Temelleri",
            "description": "Ağ güvenliği, etik hacking, güvenlik açıkları ve koruma yöntemleri. Penetrasyon testi ve güvenlik denetimi.",
            "skills_taught": ["Siber Güvenlik", "Network Security", "Etik Hacking", "Penetrasyon Testi", "Linux"]
        },
        {
            "title": "Bulut Bilişim (AWS)",
            "description": "Amazon Web Services ile bulut altyapısı yönetimi. EC2, S3, Lambda, RDS ve bulut mimarisi tasarımı.",
            "skills_taught": ["AWS", "Cloud Computing", "DevOps", "EC2", "S3", "Lambda"]
        },
        {
            "title": "Dijital Pazarlama",
            "description": "SEO, SEM, sosyal medya pazarlama, içerik pazarlama ve Google Analytics ile dijital pazarlama stratejileri.",
            "skills_taught": ["SEO", "SEM", "Sosyal Medya", "Google Analytics", "İçerik Pazarlama", "Dijital Strateji"]
        },
        {
            "title": "Grafik Tasarım",
            "description": "Adobe Photoshop, Illustrator ve InDesign ile profesyonel grafik tasarım. Logo, afiş, broşür ve dijital tasarım.",
            "skills_taught": ["Photoshop", "Illustrator", "InDesign", "Grafik Tasarım", "Görsel İletişim"]
        },
        {
            "title": "UI/UX Tasarım",
            "description": "Kullanıcı deneyimi ve arayüz tasarımı. Figma, Adobe XD ile wireframe, prototip ve kullanıcı araştırması.",
            "skills_taught": ["UI Design", "UX Design", "Figma", "Adobe XD", "Prototipleme", "Kullanıcı Araştırması"]
        },
        {
            "title": "Veri Tabanı Yönetimi",
            "description": "İlişkisel ve NoSQL veritabanları. MySQL, PostgreSQL, MongoDB ile veri modelleme, sorgulama ve optimizasyon.",
            "skills_taught": ["SQL", "MySQL", "PostgreSQL", "MongoDB", "Veritabanı Tasarımı", "NoSQL"]
        },
        {
            "title": "DevOps ve CI/CD",
            "description": "Sürekli entegrasyon ve dağıtım. Docker, Kubernetes, Jenkins, Git ile modern yazılım geliştirme süreçleri.",
            "skills_taught": ["Docker", "Kubernetes", "Jenkins", "Git", "CI/CD", "DevOps"]
        },
        {
            "title": "İş Analizi ve Proje Yönetimi",
            "description": "Agile, Scrum metodolojileri, proje planlama, risk yönetimi ve iş süreçleri analizi.",
            "skills_taught": ["Proje Yönetimi", "Agile", "Scrum", "İş Analizi", "Risk Yönetimi"]
        },
        {
            "title": "Blockchain ve Kripto",
            "description": "Blockchain teknolojisi, akıllı sözleşmeler, Ethereum, Solidity ve kripto para sistemleri.",
            "skills_taught": ["Blockchain", "Ethereum", "Solidity", "Akıllı Sözleşmeler", "Kripto"]
        },
        {
            "title": "IoT (Nesnelerin İnterneti)",
            "description": "Arduino, Raspberry Pi ile IoT projeleri. Sensörler, veri toplama ve IoT sistemleri geliştirme.",
            "skills_taught": ["Arduino", "Raspberry Pi", "IoT", "Sensörler", "Embedded Systems"]
        },
        {
            "title": "Oyun Geliştirme (Unity)",
            "description": "Unity game engine ile 2D ve 3D oyun geliştirme. C# programlama, fizik, animasyon ve oyun tasarımı.",
            "skills_taught": ["Unity", "C#", "Oyun Geliştirme", "3D Modelleme", "Game Design"]
        },
        {
            "title": "Video Prodüksiyon ve Montaj",
            "description": "Adobe Premiere Pro, After Effects ile video düzenleme, renk düzeltme, efekt ve animasyon.",
            "skills_taught": ["Premiere Pro", "After Effects", "Video Editing", "Motion Graphics", "Renk Düzeltme"]
        },
        {
            "title": "E-Ticaret Yönetimi",
            "description": "Online mağaza kurma, ürün yönetimi, ödeme sistemleri, lojistik ve müşteri ilişkileri yönetimi.",
            "skills_taught": ["E-Ticaret", "Online Satış", "Shopify", "WooCommerce", "Dijital Pazarlama"]
        },
        {
            "title": "Excel ve Veri Analizi",
            "description": "İleri seviye Excel, pivot tablolar, formüller, makrolar ve veri görselleştirme teknikleri.",
            "skills_taught": ["Excel", "Veri Analizi", "Pivot Tables", "VBA", "Veri Görselleştirme"]
        }
    ]
    
    count = 0
    for course_data in courses_data:
        course = schemas.CourseCreate(**course_data)
        crud.create_course(db=db, course=course)
        count += 1
    
    print(f"[OK] {count} kurs eklendi")
    return count

def seed_professions(db: Session):
    """Meslek verilerini yükle"""
    professions_data = [
        {
            "title": "Veri Bilimci",
            "description": "Büyük veri setlerini analiz eder, makine öğrenmesi modelleri geliştirir ve iş kararlarına yön veren içgörüler üretir.",
            "required_skills": ["Python", "Veri Analizi", "Makine Öğrenmesi", "İstatistik", "SQL", "Pandas"]
        },
        {
            "title": "Full Stack Geliştirici",
            "description": "Hem frontend hem backend teknolojileriyle çalışarak tam kapsamlı web uygulamaları geliştirir.",
            "required_skills": ["JavaScript", "React", "Node.js", "HTML", "CSS", "Veritabanı", "API Geliştirme"]
        },
        {
            "title": "Frontend Geliştirici",
            "description": "Kullanıcı arayüzleri tasarlar ve geliştirir. Modern web teknolojileri ile responsive ve kullanıcı dostu uygulamalar oluşturur.",
            "required_skills": ["HTML", "CSS", "JavaScript", "React", "Web Tasarım", "Responsive Design"]
        },
        {
            "title": "Backend Geliştirici",
            "description": "Sunucu tarafı mantığı, veritabanı yönetimi ve API geliştirme konularında uzmanlaşmış yazılım geliştirici.",
            "required_skills": ["Python", "Node.js", "API Geliştirme", "Veritabanı", "SQL", "Backend"]
        },
        {
            "title": "Mobil Uygulama Geliştirici",
            "description": "iOS ve Android platformları için mobil uygulamalar geliştirir. Native veya cross-platform teknolojiler kullanır.",
            "required_skills": ["React Native", "JavaScript", "Mobil Geliştirme", "iOS", "Android", "UI Design"]
        },
        {
            "title": "Yapay Zeka Mühendisi",
            "description": "Derin öğrenme ve yapay zeka algoritmaları geliştirerek akıllı sistemler oluşturur.",
            "required_skills": ["Python", "TensorFlow", "Derin Öğrenme", "Yapay Zeka", "Makine Öğrenmesi", "Matematik"]
        },
        {
            "title": "Siber Güvenlik Uzmanı",
            "description": "Bilgi sistemlerini korur, güvenlik açıklarını tespit eder ve siber saldırılara karşı önlemler alır.",
            "required_skills": ["Siber Güvenlik", "Network Security", "Etik Hacking", "Linux", "Penetrasyon Testi"]
        },
        {
            "title": "DevOps Mühendisi",
            "description": "Yazılım geliştirme ve operasyon süreçlerini otomatikleştirir, CI/CD pipeline'ları kurar ve yönetir.",
            "required_skills": ["Docker", "Kubernetes", "Jenkins", "Git", "CI/CD", "Linux", "Cloud Computing"]
        },
        {
            "title": "Cloud Architect",
            "description": "Bulut altyapısı tasarlar ve yönetir. AWS, Azure veya GCP platformlarında ölçeklenebilir sistemler oluşturur.",
            "required_skills": ["AWS", "Cloud Computing", "DevOps", "Network", "Güvenlik", "Sistem Tasarımı"]
        },
        {
            "title": "UI/UX Tasarımcı",
            "description": "Kullanıcı deneyimi araştırması yapar, arayüz tasarımları oluşturur ve kullanıcı odaklı ürünler geliştirir.",
            "required_skills": ["UI Design", "UX Design", "Figma", "Adobe XD", "Prototipleme", "Kullanıcı Araştırması"]
        },
        {
            "title": "Grafik Tasarımcı",
            "description": "Görsel içerik ve tasarımlar oluşturur. Marka kimliği, reklam materyalleri ve dijital tasarımlar üretir.",
            "required_skills": ["Photoshop", "Illustrator", "InDesign", "Grafik Tasarım", "Görsel İletişim"]
        },
        {
            "title": "Dijital Pazarlama Uzmanı",
            "description": "Online pazarlama stratejileri geliştirir, SEO/SEM çalışmaları yapar ve dijital kampanyalar yönetir.",
            "required_skills": ["SEO", "SEM", "Sosyal Medya", "Google Analytics", "İçerik Pazarlama", "Dijital Strateji"]
        },
        {
            "title": "Veri Tabanı Yöneticisi",
            "description": "Veritabanı sistemlerini tasarlar, kurar, yönetir ve optimize eder. Veri güvenliği ve yedekleme süreçlerini yönetir.",
            "required_skills": ["SQL", "MySQL", "PostgreSQL", "Veritabanı Tasarımı", "Performans Optimizasyonu"]
        },
        {
            "title": "Proje Yöneticisi",
            "description": "Yazılım projelerini planlar, yönetir ve takip eder. Agile/Scrum metodolojileri ile ekip koordinasyonu sağlar.",
            "required_skills": ["Proje Yönetimi", "Agile", "Scrum", "İş Analizi", "Risk Yönetimi", "İletişim"]
        },
        {
            "title": "Blockchain Geliştirici",
            "description": "Blockchain tabanlı uygulamalar ve akıllı sözleşmeler geliştirir. Kripto para sistemleri üzerinde çalışır.",
            "required_skills": ["Blockchain", "Ethereum", "Solidity", "Akıllı Sözleşmeler", "Kripto", "JavaScript"]
        },
        {
            "title": "IoT Geliştirici",
            "description": "Nesnelerin interneti sistemleri tasarlar ve geliştirir. Gömülü sistemler ve sensör ağları üzerinde çalışır.",
            "required_skills": ["Arduino", "Raspberry Pi", "IoT", "Sensörler", "Embedded Systems", "Python"]
        },
        {
            "title": "Oyun Geliştirici",
            "description": "Bilgisayar ve mobil oyunlar geliştirir. Game engine'ler kullanarak 2D ve 3D oyunlar oluşturur.",
            "required_skills": ["Unity", "C#", "Oyun Geliştirme", "3D Modelleme", "Game Design", "Programlama"]
        },
        {
            "title": "Video Editörü",
            "description": "Video içeriklerini düzenler, efekt ve animasyon ekler. Profesyonel video prodüksiyon süreçlerini yönetir.",
            "required_skills": ["Premiere Pro", "After Effects", "Video Editing", "Motion Graphics", "Renk Düzeltme"]
        },
        {
            "title": "E-Ticaret Uzmanı",
            "description": "Online satış platformlarını yönetir, ürün stratejileri geliştirir ve dijital satış süreçlerini optimize eder.",
            "required_skills": ["E-Ticaret", "Online Satış", "Dijital Pazarlama", "Müşteri İlişkileri", "Veri Analizi"]
        },
        {
            "title": "İş Analisti",
            "description": "İş süreçlerini analiz eder, gereksinim toplama ve dokümantasyon yapar. Teknik ve iş ekipleri arasında köprü görevi görür.",
            "required_skills": ["İş Analizi", "Proje Yönetimi", "SQL", "Excel", "Veri Analizi", "İletişim"]
        }
    ]
    
    count = 0
    for profession_data in professions_data:
        profession = schemas.ProfessionCreate(**profession_data)
        crud.create_profession(db=db, profession=profession)
        count += 1
    
    print(f"[OK] {count} meslek eklendi")
    return count

def main():
    """Ana fonksiyon"""
    print("\n" + "="*50)
    print("VERİ YÜKLEME BAŞLIYOR")
    print("="*50 + "\n")
    
    # Veritabanı oturumu oluştur
    db = SessionLocal()
    
    try:
        # Mevcut verileri temizle
        clear_data(db)
        
        # Yeni verileri yükle
        courses_count = seed_courses(db)
        professions_count = seed_professions(db)
        
        print("\n" + "="*50)
        print("VERİ YÜKLEME TAMAMLANDI!")
        print("="*50)
        print(f"\nToplam {courses_count} kurs ve {professions_count} meslek yüklendi.")
        print("\nVeritabani basariyla guncellendi! [OK]\n")
        
    except Exception as e:
        print(f"\n[ERROR] HATA: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()
