from google import genai

def run_process_analyst(process_description, api_key=None):
    """
    Ajan 1: Endüstri Mühendisliği & Lean Six Sigma Perspektifi
    Mevcut (As-Is) süreçteki darboğazları, israfları (Muda) ve otomasyon adaylarını analiz eder.
    """
    if api_key and api_key.strip():
        client = genai.Client(api_key=api_key.strip())
        prompt = f"""
        Sen kıdemli bir Endüstri Mühendisi ve Yalın Altı Sigma (Lean Six Sigma) Uzmanısın.
        Aşağıdaki mevcut iş/ERP sürecini (As-Is) analiz et:
        
        SÜREÇ TANIMI: {process_description}
        
        Lütfen şu 3 başlıkta net analiz sun:
        1. 🔍 Mevcut Süreçteki Darboğazlar (Bottlenecks)
        2. 🗑️ Katma Değersiz Adımlar ve İsraflar (Muda - Bekleme, Manuel Veri Girişi, Hata/Tekrar İşleme)
        3. ⚡ Yüksek Potansiyelli Otomasyon & AI Aday Noktaları
        """
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return response.text

    # API Anahtarı yoksa Akıllı Simülasyon Çıktısı
    return """
### 1. 🔍 Mevcut Süreçteki Darboğazlar (Bottlenecks)
* **Manuel Onay ve Veri Aktarımı:** Farklı departmanlar ve ERP ekranları arasında e-posta/Excel üzerinden yürüyen manuel teyit mekanizması süreç çevrim süresini (Cycle Time) uzatmaktadır.
* **Kural Bazlı Kontrollerin İnsan Tarafından Yapılması:** Standart sapma ve limit kontrollerinin uzman personel tarafından tek tek incelenmesi yüksek iş yükü yaratmaktadır.

### 2. 🗑️ Katma Değersiz Adımlar ve İsraflar (Muda)
* **Bekleme Süreleri (Waiting):** Onay zincirindeki yöneticilerin dönüş süreleri toplam süreç süresinin %60'ını oluşturmaktadır.
* **Tekrarlı Veri Girişi (Over-processing):** Aynı verinin hem ERP'ye hem de raporlama tablolarına mükerrer işlenmesi hata riskini artırmaktadır.

### 3. ⚡ Yüksek Potansiyelli Otomasyon & AI Aday Noktaları
* **Veri Doğrulama & Anomali Tespiti:** Otonom Ajan (Autonomous Agent) adayı.
* **Karar Destek & Özetleme:** Copilot (İnsan Destekli AI) adayı.
    """
