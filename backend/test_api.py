import requests
import json

def test_recommendation():
    url = "http://127.0.0.1:8000/recommend/"
    data = {
        "interests": ["Python", "Yapay Zeka"],
        "current_skills": ["Temel Bilgisayar"],
        "goals": ["Yazılımcı Olmak"]
    }
    
    print(f"Test isteği gönderiliyor: {url}")
    try:
        response = requests.post(url, json=data)
        if response.status_code == 200:
            result = response.json()
            print("\n✅ API Başarılı!")
            print("\nÖNERİLEN KURSLAR:")
            for course in result.get('recommended_courses', []):
                print(f"- {course['title']}")
            
            print("\nUYGUN MESLEKLER:")
            for profession in result.get('recommended_professions', []):
                print(f"- {profession['title']}")
        else:
            print(f"❌ Hata: {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"❌ Bağlantı Hatası: {e}")

if __name__ == "__main__":
    test_recommendation()
