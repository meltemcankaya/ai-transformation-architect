from agents.process_analyst import run_process_analyst
from agents.solution_architect import run_solution_architect, get_architecture_diagram
from agents.org_change_architect import run_org_change_architect
from agents.governance_architect import run_governance_architect

def execute_transformation_pipeline(process_description, api_key=None):
    """
    4 Uzman Ajanı sıralı (Sequential) bir mimariyle birbirine bağlar.
    Her ajanın çıktısı bir sonraki ajanın bağlamını (Context) besler.
    """
    # 1. Aşama: Endüstri Mühendisi mevcut süreci analiz eder (As-Is)
    as_is_report = run_process_analyst(process_description, api_key)

    # 2. Aşama: AI Çözüm Mimarı, As-Is çıktısını alarak To-Be mimarisini çizer
    to_be_report = run_solution_architect(process_description, as_is_report, api_key)
    diagram_dot = get_architecture_diagram()

    # 3. Aşama: MBA / Organizasyon Mimarı, yeni mimariye göre insan & rol dönüşümünü planlar
    org_change_report = run_org_change_architect(process_description, to_be_report, api_key)

    # 4. Aşama: PMP & ISO 42001 Mimarı, yol haritası, ROI ve denetim kontrollerini çıkarır
    governance_report = run_governance_architect(process_description, to_be_report, api_key)

    # Tüm çıktıları tek bir Yönetim Kurulu (Executive Blueprint) raporunda birleştirir
    full_blueprint = f"""#  KURUMSAL AI DÖNÜŞÜM MİMARİSİ RAPORU (EXECUTIVE BLUEPRINT)

##  Analiz Edilen Süreç
{process_description}

---
## 1️⃣ AŞAMA: SÜREÇ ANALİZİ & DARBOĞAZ TESPİTİ (Endüstri Müh. & Lean Six Sigma)
{as_is_report}

---
## 2️⃣ AŞAMA: HEDEF AGENTIC AI MİMARİSİ (AB-100 Çözüm Mimarlığı)
{to_be_report}

---
## 3️⃣ AŞAMA: ORGANİZASYONEL DEĞİŞİM & KÜLTÜR DÖNÜŞÜMÜ (MBA & ADKAR Modeli)
{org_change_report}

---
## 4️⃣ AŞAMA: UYGULAMA YOL HARİTASI, ROI & YÖNETİŞİM (PMP & ISO 42001 / 27001)
{governance_report}
"""

    return {
        "as_is": as_is_report,
        "to_be": to_be_report,
        "diagram": diagram_dot,
        "org_change": org_change_report,
        "governance": governance_report,
        "full_blueprint": full_blueprint
    }
