# 🤖 AI Kariyer Rehberi (AI Career Guide)

Bu uygulama, kullanıcıların ilgi alanlarına ve becerilerine göre en uygun **DİGEM** kurslarını ve kariyer yollarını öneren yapay zeka destekli bir platformdur.

[Turkish README Below](#özellikler) | [English README Below](#features-english)

---

## Özellikler

- **Yapay Zeka Destekli Öneriler:** TF-IDF ve Kosinüs Benzerliği algoritmaları ile kişiselleştirilmiş sonuçlar.
- **DİGEM Kurs Entegrasyonu:** Gerçek kurs verileri ile eşleştirme.
- **Modern Arayüz:** React, Tailwind CSS ve Lucide ikonları ile şık ve responsive tasarım.
- **Hızlı Backend:** FastAPI ile yüksek performanslı API altyapısı.

## Kurulum ve Çalıştırma

### 1. Depoyu Klonlayın
```bash
git clone https://github.com/onder-altintas/ai-kariyer-rehberi.git
cd ai-kariyer-rehberi
```

### 2. Backend Kurulumu
```bash
cd backend
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
python init_db.py    # Veritabanını oluşturur
python seed_data.py  # Örnek verileri yükler
python -m uvicorn main:app --reload
```

### 3. Frontend Kurulumu
Ayrı bir terminalde:
```bash
cd frontend
npm install
npm run dev
```

---

## Features (English)

- **AI-Powered Recommendations:** Personalized results using TF-IDF and Cosine Similarity.
- **DİGEM Course Integration:** Matches users with real course data.
- **Modern UI:** Sleek and responsive design built with React and Tailwind CSS.
- **Fast Backend:** High-performance API powered by FastAPI.

## Tech Stack

- **Frontend:** React, Vite, Tailwind CSS, Axios, Lucide
- **Backend:** Python, FastAPI, SQLAlchemy, SQLite
- **AI/ML:** Scikit-learn (TF-IDF), Pandas

---

## Ekran Görüntüleri

*(Buraya projenizin ekran görüntülerini ekleyebilirsiniz)*

## Lisans

MIT
