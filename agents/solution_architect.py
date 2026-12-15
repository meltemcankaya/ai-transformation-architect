from google import genai

def run_solution_architect(process_description, as_is_analysis, api_key=None):
    """
    Ajan 2: Microsoft AB-100 Agentic AI Çözüm Mimarı Perspektifi
    As-Is analizini alır ve To-Be (Gelecek Durum) Agentic AI mimarisini tasarlar.
    """
    if api_key and api_key.strip():
        client = genai.Client(api_key=api_key.strip())
        prompt = f"""
        Sen bir Kurumsal Agentic AI Çözüm Mimarısın (Microsoft AB-100 seviyesinde).
        Mevcut süreci ve Endüstri Mühendisinin tespit ettiği darboğazları inceleyerek yeni nesil 'To-Be' mimarisini tasarla.

        SÜREÇ: {process_description}
        AS-IS ANALİZİ: {as_is_analysis}

        Lütfen şu 3 başlıkta mimari tasarım sun:
        1. 🏗️ Hedef (To-Be) Agentic AI Mimarisi (Hangi adımlar Otonom Ajan, hangi adımlar Human-in-the-Loop Copilot olacak?)
        2. 🔌 Kurumsal Veri & ERP Entegrasyon Katmanı (RAG, Dataverse/ERP API, Orchestration)
        3. 📈 Beklenen Operasyonel Kazanımlar (Çevrim süresi kısalması ve hata oranı düşüşü tahmini)
        """
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return response.text

    return """
### 1. 🏗️ Hedef (To-Be) Agentic AI Mimarisi
* **Tetikleyici & Veri Toplama Ajanı (Autonomous):** ERP'de ilgili kayıt oluştuğu an API/Webhook üzerinden tetiklenir, geçmiş verileri ve kuralları (RAG) otomatik çeker.
* **Analiz & Skorlama Ajanı (Autonomous):** Kural dışı durumları ve riskleri puanlar; standart işlemleri insan müdahalesi olmadan onaylar (Straight-Through Processing).
* **Yönetici Karar Copilot'u (Human-in-the-Loop):** Yalnızca yüksek riskli veya eşik üstü istisnaları gerekçeli özetle birlikte ilgili yöneticinin onayına sunar.

### 2. 🔌 Kurumsal Veri & ERP Entegrasyon Katmanı
* **Grounding (RAG):** Kurumsal prosedürler, geçmiş işlem logları ve tedarikçi/müşteri sözleşmeleri vektör veritabanı üzerinden ajanlara bağlanır.
* **Orkestrasyon:** Çoklu ajanlar arası görev dağılımı merkezi bir orkestratör üzerinden denetlenebilir loglarla (Audit Trail) yürütülür.

### 3. 📈 Beklenen Operasyonel Kazanımlar
* **Çevrim Süresi (Lead Time):** %65 - %75 oranında kısalma.
* **Operasyonel Hata Oranı:** Manuel veri kontrolünden kaynaklı hatalarda %90 azalma.
    """

def get_architecture_diagram():
    """Eski ve Yeni Mimariyi karşılaştıran Graphviz DOT şemasını döndürür."""
    return """
    digraph G {
        rankdir=LR;
        bgcolor="transparent";
        node [shape=box, style="rounded,filled", fontname="Arial", fontsize=10, margin="0.15,0.1"];
        edge [fontname="Arial", fontsize=9, color="#64748b"];

        subgraph cluster_asis {
            label="AS-IS (Geleneksel Manuel Süreç)";
            style=dashed; color="#94a3b8"; fontcolor="#475569";
            A1 [label="Manuel Talep / Veri Girişi", fillcolor="#fee2e2", color="#ef4444"];
            A2 [label="E-posta / Excel Kontrolü", fillcolor="#fee2e2", color="#ef4444"];
            A3 [label="Çok Kademeli İnsan Onayı", fillcolor="#fee2e2", color="#ef4444"];
            A4 [label="ERP Manuel Kayıt", fillcolor="#fee2e2", color="#ef4444"];
            A1 -> A2 -> A3 -> A4;
        }

        subgraph cluster_tobe {
            label="TO-BE (Agentic AI Dönüşüm Mimarisi)";
            style=filled; fillcolor="#f8fafc"; color="#3b82f6"; fontcolor="#1d4ed8";
            T1 [label="ERP Olay Tetikleyici (Event)", fillcolor="#dbeafe", color="#2563eb"];
            T2 [label="Otonom Analiz & RAG Ajanı", fillcolor="#dcfce7", color="#16a34a"];
            T3 [label="Standart İşlem: Oto-Onay", fillcolor="#dcfce7", color="#16a34a"];
            T4 [label="İstisna: Yönetici Copilot (HITL)", fillcolor="#fef9c3", color="#ca8a04"];
            T5 [label="ISO 42001 Denetim Logu & ERP", fillcolor="#e0e7ff", color="#4f46e5"];

            T1 -> T2;
            T2 -> T3 [label="Düşük Risk"];
            T2 -> T4 [label="Yüksek Risk"];
            T3 -> T5;
            T4 -> T5 [label="İnsan Onayı"];
        }
    }
    """
