
import streamlit as st
from predict import atik_tahmin_et

st.set_page_config(
    page_title="Akıllı Atık Ayrıştırma",
    page_icon="♻️",
    layout="wide"
)


st.markdown("""
<style>
.stApp {
    background-color: #f2f7f3;
}

.main-title {
    text-align: center;
    color: #176b45;
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #52665a;
    font-size: 18px;
}

.info-card {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #dce9df;
    min-height: 150px;
}

.result-card {
    background-color: #e0f2e6;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">♻️ Akıllı Atık Ayrıştırma</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Yapay zekâ ile atıklarını tanı, doğayı koru!</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# Proje tanıtımı
st.subheader("🌍 Projemiz Hakkında")

st.write("""
Bu proje, yüklenen atık fotoğraflarını yapay zekâ kullanarak
Plastik, Kâğıt, Cam ve Metal olmak üzere dört sınıfa ayırır.
Amacımız geri dönüşüm bilincini artırmak ve atıkların doğru
şekilde ayrıştırılmasına yardımcı olmaktır.
""")

st.divider()

# Atık türleri
st.subheader("🗂️ Tanıyabildiğim Atık Türleri")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="info-card">
        <h2>🧴</h2>
        <h3>Plastik</h3>
        <p>Plastik şişeler ve ambalajlar</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h2>📄</h2>
        <h3>Kâğıt</h3>
        <p>Gazete, defter ve kâğıtlar</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h2>🍾</h2>
        <h3>Cam</h3>
        <p>Cam şişeler ve kavanozlar</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="info-card">
        <h2>🥫</h2>
        <h3>Metal</h3>
        <p>Metal kutular ve içecek kutuları</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()


st.subheader("📸 Atığını Yapay Zekâya Tanıt")

st.write("Bilgisayarından bir atık fotoğrafı seç.")

fotograf = st.file_uploader(
    "Fotoğraf yükle",
    type=["jpg", "jpeg", "png"]
)

turkce_isimler = {
    "plastic": "Plastik",
    "paper": "Kâğıt",
    "glass": "Cam",
    "metal": "Metal"
}

oneriler = {
    "plastic": "Plastik atıkları uygun plastik geri dönüşüm kutusuna bırak.",
    "paper": "Kâğıtları temiz ve kuru şekilde kâğıt geri dönüşüm kutusuna bırak.",
    "glass": "Cam şişe ve kavanozları cam geri dönüşüm kutusuna bırak.",
    "metal": "Metal kutuları uygun metal geri dönüşüm kutusuna bırak."
}

if fotograf is not None:

    st.image(
        fotograf,
        caption="Yüklenen atık fotoğrafı",
        width=350
    )

    if st.button("♻️ Atığı Tanı", use_container_width=True):

        with st.spinner("Yapay zekâ fotoğrafı analiz ediyor..."):

            try:
                atik_turu, guven = atik_tahmin_et(fotograf)

                st.success("Analiz tamamlandı!")

                st.markdown(
                    f'<div class="result-card">'
                    f'<h2>🌱 Tahmin Edilen Atık</h2>'
                    f'<h1>{turkce_isimler[atik_turu]}</h1>'
                    f'<h3>Güven Puanı: %{guven:.2f}</h3>'
                    f'</div>',
                    unsafe_allow_html=True
                )

                st.subheader("♻️ Geri Dönüşüm Önerisi")

                st.info(oneriler[atik_turu])

            except Exception as hata:
                st.error(f"Bir hata oluştu: {hata}")

st.divider()

st.markdown("""
<div style="text-align:center; color:#52665a;">
    <h4>♻️ Akıllı Atık Ayrıştırma ve Geri Dönüşüm Projesi</h4>
    <p>Temiz bir gelecek için atıklarını doğru ayrıştır!</p>
</div>
""", unsafe_allow_html=True)
