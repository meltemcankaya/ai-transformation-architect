import streamlit as st
from orchestrator import execute_transformation_pipeline

st.set_page_config(
    page_title="Enterprise AI Transformation Architect",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ Kurumsal AI Dönüşüm Mimarı & Süreç Yeniden Tasarım Stüdyosu")
st.markdown("Endüstri Mühendisliği | PMP | MBA (Değişim Yönetimi) | ISO 42001 | AB-100 Agentic AI Mimarisi")
st.divider()

with st.sidebar:
    st.header("⚙️ Mimari Stüdyo Ayarları")
    api_key = st.text_input(
        "Google Gemini API Key (Opsiyonel)",
        type="password",
        help="Boş bırakırsanız 4 uzman ajanın yerleşik simülasyon motoru çalışır."
    )
    st.info("💡 Multi-Agent Orkestrasyon: Bu sistem 4 farklı uzmanlık rolündeki AI ajanını sırayla çalıştırarak uçtan uca dönüşüm mimarisi üretir.")
    st.divider()
    st.markdown("### 🧩 Aktif Ajan Zinciri")
    st.markdown("1. Süreç Analisti (As-Is & Lean)")
    st.markdown("2. AI Çözüm Mimarı (To-Be & AB-100)")
    st.markdown("3. Değişim Mimarı (MBA & ADKAR)")
    st.markdown("4. Yönetişim Mimarı (PMP & ISO 42001)")

st.subheader("📌 Dönüştürülecek İş / ERP Süreci Tanımı")

scenarios = {
    "Özel bir süreç tanımlayacağım...": "",
    "Senaryo 1: Tedarikçi Teklif Değerlendirme & Satın Alma Onayı": "Satın alma talebi açıldıktan sonra uzmanlar en az 3 tedarikçiden e-posta ile PDF teklif topluyor, fiyatları Excel'e manuel girip karşılaştırıyor ve tutara göre 3 farklı yöneticiden sırayla e-posta onayı alarak ERP'de siparişe dönüştürüyor.",
    "Senaryo 2: Müşteri Şikayet Yönetimi & Kalite Kök Neden Analizi": "Müşterilerden gelen kalite şikayetleri çağrı merkezi tarafından ERP'ye giriliyor, kalite mühendisi geçmiş üretim partilerini manuel tarayıp kök neden raporu hazırlıyor ve müşteriye dönüş süresi ortalama 5 günü buluyor.",
    "Senaryo 3: Üretim Planlama & Hammadde Stok Optimizasyonu": "Haftalık üretim planı her pazartesi sabahı satış tahminleri ve mevcut depo stokları Excel'de birleştirilerek manuel oluşturuluyor; ani sipariş değişikliklerinde hammadde eksikliği veya fazla stok maliyeti oluşuyor."
}

selected_scenario = st.selectbox("Örnek Kurumsal Dönüşüm Senaryosu Seçin:", list(scenarios.keys()))
process_input = st.text_area(
    "Mevcut Süreç (As-Is) Detayları:",
    value=scenarios[selected_scenario],
    height=120,
    placeholder="Dönüştürmek istediğiniz manuel veya yarı-otomatik ERP iş sürecini buraya yazın..."
)

run_btn = st.button(
    "🚀 Uçtan Uca Dönüşüm Mimarisini Oluştur (4 Ajanı Çalıştır)",
    type="primary",
    use_container_width=True
)

if run_btn:
    if not process_input.strip():
        st.warning("Lütfen dönüştürülecek bir süreç tanımı girin veya yukarıdan hazır bir senaryo seçin.")
    else:
        with st.spinner("4 Uzman Ajan sırayla çalışıyor: As-Is Analizi -> To-Be Mimarisi -> ADKAR Değişim Planı -> ISO 42001 Yol Haritası..."):
            results = execute_transformation_pipeline(process_input, api_key)
        st.success("✅ Kurumsal Dönüşüm Mimarisi Başarıyla Oluşturuldu!")

        as_is_tab, to_be_tab, org_change_tab, governance_tab = st.tabs(
            ["As-Is Analizi", "To-Be Mimarisi", "Değişim Yönetimi", "Yönetişim"]
        )

        with as_is_tab:
            st.markdown(results["as_is"])

        with to_be_tab:
            st.markdown(results["to_be"])
            st.graphviz_chart(results["diagram"])

        with org_change_tab:
            st.markdown(results["org_change"])

        with governance_tab:
            st.markdown(results["governance"])

        st.download_button(
            label="📥 Tam Dönüşüm Planını İndir",
            data=results["full_blueprint"],
            file_name="kurumsal_donusum_mimarisi.md",
            mime="text/markdown",
            use_container_width=True,
        )
        