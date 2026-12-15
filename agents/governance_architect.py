from google import genai

def run_governance_architect(process_description, to_be_architecture, api_key=None):
    """
    Ajan 4: PMP, ISO/IEC 27001 ve ISO/IEC 42001 Baş Denetçi Perspektifi
    Dönüşüm yol haritasını, yatırım geri dönüşünü (ROI) ve AI yönetişim kontrollerini çıkarır.
    """
    if api_key and api_key.strip():
        client = genai.Client(api_key=api_key.strip())
        prompt = f"""
        Sen PMP sertifikalı kıdemli bir Proje Yöneticisi ve aynı zamanda ISO 27001 & ISO 42001 Baş Denetçisisin.
        Tasarlanan AI dönüşüm mimarisi için uygulama yol haritası ve yönetişim çerçevesi oluştur:

        SÜREÇ: {process_description}
        YENİ AI MİMARİSİ: {to_be_architecture}

        Lütfen şu 3 başlıkta net çıktı sun:
        1. 🗓️ PMP Fazlandırılmış Uygulama Yol Haritası (Faz 1: Pilot/MVP, Faz 2: Entegrasyon, Faz 3: Otonom Ölçekleme)
        2. 🛡️ ISO/IEC 42001 & 27001 Yönetişim ve Güvenlik Kontrolleri (Human-in-the-loop eşikleri, Açıklanabilirlik, Veri Gizliliği, Denetim İzi)
        3. 💰 Tahmini ROI (Yatırım Geri Dönüşü) ve Başarı Kriterleri (KPI)
        """
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return response.text

    return """
### 1. 🗓️ PMP Fazlandırılmış Uygulama Yol Haritası
* **Faz 1 (Hafta 1-4 - MVP & Shadow Mode):** AI ajanları mevcut ERP verisi üzerinde sadece öneri üretir (Karar yetkisi %100 insandadır). Doğruluk oranı ölçülür.
* **Faz 2 (Hafta 5-8 - Kontrollü Otomasyon):** Düşük riskli ve belirli limit altındaki işlemler otonom onaya açılır; istisnalar Copilot ile yöneticiye düşer.
* **Faz 3 (Hafta 9-12 - Tam Entegrasyon & Sürekli İyileştirme):** Tüm birimler canlıya alınır ve ISO 42001 periyodik performans denetimi başlatılır.

### 2. 🛡️ ISO/IEC 42001 & 27001 Yönetişim ve Güvenlik Kontrolleri
* **İnsan Gözetimi (Human-in-the-Loop - ISO 42001):** Finansal/kritik eşik üzerindeki hiçbir işlem insan onayı olmadan tamamlanamaz.
* **Şeffaflık ve Açıklanabilirlik (Explainability):** Ajanın verdiği her kararın yanında hangi kurala/veriye dayandığı loglanır.
* **Veri Güvenliği (ISO 27001):** Kurumsal veriler dış modellere gönderilmeden önce maskelenir (PII Masking) ve RBAC yetki matrisi uygulanır.

### 3. 💰 Tahmini ROI ve Başarı Kriterleri (KPI)
* **Geri Ödeme Süresi (Payback Period):** Tahmini 4 - 6 ay.
* **Temel KPI'lar:** Süreç çevrim süresinde %70 azalma, denetim bulgularında %85 düşüş, çalışan memnuniyet skoru.
    """
