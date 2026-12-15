from google import genai

def run_org_change_architect(process_description, to_be_architecture, api_key=None):
    """
    Ajan 3: Yönetim & Organizasyon (MBA) ve Değişim Yönetimi Mimarı Perspektifi
    Yeni AI mimarisinin roller, yetkinlikler ve organizasyonel kültür üzerindeki etkisini planlar.
    """
    if api_key and api_key.strip():
        client = genai.Client(api_key=api_key.strip())
        prompt = f"""
        Sen Yönetim ve Organizasyon (MBA) uzmanlığına sahip kıdemli bir Kurumsal Değişim Yönetimi Mimarısın.
        Tasarlanan yeni 'To-Be' Agentic AI mimarisinin organizasyon ve çalışanlar üzerindeki etkisini analiz et:

        SÜREÇ: {process_description}
        YENİ AI MİMARİSİ: {to_be_architecture}

        Lütfen şu 3 başlıkta stratejik değişim planı sun:
        1. 👥 Rol ve Sorumluluk Dönüşümü (Mevcut roller nasıl evrilecek? 'Operasyonel Veri Girişçisi'nden 'AI Denetçisi / İstisna Yöneticisi'ne geçiş)
        2. 🎓 Yetkinlik Gelişimi (Upskilling) ve Eğitim İhtiyacı
        3. 🤝 ADKAR Modeli ile Değişim Direnci Yönetimi (Farkındalık, Arzu, Bilgi, Yetenek, Pekiştirme adımları)
        """
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return response.text

    return """
### 1. 👥 Rol ve Sorumluluk Dönüşümü
* **Operasyonel Uzmanlar:** Rutin veri kontrolü ve evrak takibi görevlerinden çıkarak, AI ajanlarının ürettiği istisnaları yöneten **"Süreç İstisna Denetçisi (AI Exception Handler)"** rolüne evrilecektir.
* **Orta Kademe Yöneticiler:** Mikro onay süreçleri yerine KPI izleme, stratejik tedarikçi/müşteri ilişkileri ve AI kural setlerinin güncellenmesi sorumluluğunu üstlenecektir.

### 2. 🎓 Yetkinlik Gelişimi (Upskilling) Planı
* **Prompt & Copilot Okuryazarlığı:** Tüm süreç sahiplerine Copilot çıktılarını doğrulama ve doğru soru sorma eğitimleri verilmelidir.
* **Veri Analitiği ve Kök Neden Analizi:** Sistemin işaretlediği anomalileri yorumlayabilme yetkinliği kazandırılmalıdır.

### 3. 🤝 ADKAR Modeli ile Değişim Direnci Yönetimi
* **Awareness & Desire (Farkındalık ve İstek):** Çalışanlara AI ajanlarının işlerini ellerinden almak için değil, angarya iş yükünü azaltmak için kurgulandığı somut zaman tasarrufu verileriyle anlatılmalıdır.
* **Knowledge & Ability (Bilgi ve Yetenek):** Canlıya geçiş öncesi "Gölge Mod (Shadow Mode)" çalıştırılarak kullanıcıların güvenli ortamda pratik yapması sağlanmalıdır.
* **Reinforcement (Pekiştirme):** İlk 30-60-90 günde elde edilen hız ve hata azalması kazanımları ekiplerle paylaşılmalıdır.
    """
