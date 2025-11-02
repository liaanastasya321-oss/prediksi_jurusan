import streamlit as st
import pandas as pd
# import io # <-- io TIDAK DIPERLUKAN LAGI

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Tes Jurusan Impianmu v4.0",
    page_icon="🚀",
    layout="wide"
)

# --- DATA BANK SOAL ---
BANK_SOAL = {
    "Saya lebih suka bekerja dengan data dan angka daripada dengan orang.": "SD",
    "Saya tertarik untuk merancang dan membangun sebuah aplikasi atau website.": "SI",
    "Saya menikmati kegiatan praktikum di laboratorium untuk menguji hipotesis.": "KIM",
    "Saya gemar mengamati dan mempelajari perilaku makhluk hidup di alam.": "BIO",
    "Saya tertarik dengan cara kerja sistem komputer dan jaringan.": "SI",
    "Saya suka memecahkan teka-teki logika dan matematika.": "SD",
    "Saya tertarik untuk mempelajari struktur molekul dan reaksi kimia.": "KIM",
    "Saya peduli dengan isu-isu lingkungan dan konservasi alam.": "BIO",
    "Saya suka menganalisis data untuk menemukan pola atau tren yang tersembunyi.": "SD",
    "Saya tertarik pada proses bisnis dan bagaimana teknologi bisa membantunya.": "SI",
    "Saya suka mempelajari tentang genetika, DNA, dan evolusi.": "BIO",
    "Saya tertarik pada pengembangan material baru, seperti obat-obatan atau polimer.": "KIM",
    "Saya lebih suka pekerjaan yang terstruktur dan memiliki alur yang jelas.": "SI",
    "Saya menikmati membuat model prediksi (machine learning) berdasarkan data.": "SD",
    "Saya suka menghabiskan waktu di luar ruangan (alam terbuka) untuk observasi.": "BIO",
    "Saya teliti dan memperhatikan detail saat melakukan eksperimen.": "KIM",
    "Saya pandai dalam mengorganisir informasi dan membuat sistem yang efisien.": "SI",
    "Saya penasaran dengan komposisi zat dan bagaimana mereka berinteraksi.": "KIM",
    "Saya suka membaca artikel ilmiah tentang penemuan biologi atau medis terbaru.": "BIO",
    "Saya percaya bahwa data adalah 'emas baru' dan ingin tahu cara mengolahnya.": "SD",
}

# --- DATA DESKRIPSI JURUSAN ---
DESKRIPSI_JURUSAN = {
    "Sistem Informasi": {
        "emoji": "💻",
        "deskripsi": "Jurusan ini adalah jembatan antara ilmu komputer dan bisnis. Kamu akan belajar cara merancang, membangun, dan mengelola sistem teknologi informasi (TI) untuk memenuhi kebutuhan organisasi dan bisnis. Fokusnya pada efisiensi proses dan manajemen proyek TI."
    },
    "Sains Data": {
        "emoji": "📊",
        "deskripsi": "Ini adalah bidang ilmu yang 'seksi'! Kamu akan belajar cara mengumpulkan, membersihkan, menganalisis, dan menginterpretasi data dalam jumlah besar (Big Data). Kamu akan banyak bermain dengan statistika, matematika, dan coding (seperti Python) untuk membuat model prediksi (Machine Learning) dan menemukan wawasan tersembunyi dari data."
    },
    "Biologi": {
        "emoji": "🧬",
        "deskripsi": "Jurusan ini mempelajari segala sesuatu tentang kehidupan. Mulai dari struktur terkecil seperti sel dan DNA, hingga organisme kompleks seperti manusia, hewan, tumbuhan, dan ekosistem tempat mereka tinggal. Kamu akan banyak melakukan praktikum, baik di lab maupun di lapangan."
    },
    "Kimia": {
        "emoji": "🧪",
        "deskripsi": "Di sini kamu akan jadi 'penyihir' modern! Jurusan Kimia mempelajari tentang materi, sifatnya, strukturnya, dan perubahan (reaksi) yang dialaminya. Kamu akan menghabiskan banyak waktu di laboratorium untuk melakukan sintesis, analisis, dan eksperimen dengan berbagai zat kimia."
    }
}

# --- Inisialisasi Session State ---
if 'page' not in st.session_state:
    st.session_state.page = 'welcome'
if 'nama' not in st.session_state:
    st.session_state.nama = ''
if 'scores' not in st.session_state:
    st.session_state.scores = {}
# if 'uploaded_image' not in st.session_state: # <-- TIDAK DIPERLUKAN LAGI
#     st.session_state.uploaded_image = None

# --- FUNGSI UNTUK NAVIGASI ---
def pindah_halaman(halaman):
    st.session_state.page = halaman
    st.rerun()

# =============================================================================
# --- HALAMAN 1: WELCOME / SELAMAT DATANG (FINAL) ---
# =============================================================================
def halaman_welcome():
    col1, col2 = st.columns([1.2, 1])
    
    with col1:
        st.title("🚀Tes Jurusan Impianmu🚀")
        st.header("Cari tahu takdir Saintek-mu dengan gaya yang lebih seru dan berwarna!")
        
        st.info(
            "Aplikasi ini akan membantumu melihat kecocokan minatmu dengan **4 Program Studi** "
            "pilihan di Fakultas Sains dan Teknologi: **Sistem Informasi, Sains Data, Kimia, dan Biologi**.\n\n"
            "Jawab 20 pertanyaan dengan jujur untuk hasil terbaik!"
        )
        
        st.subheader("Yuk, Kenalan Dulu!")
        nama = st.text_input("Siapa nama kamu?", key="input_nama")
        
        if st.button("Mulai Tes!", type="primary", use_container_width=True):
            if nama:
                st.session_state.nama = nama
                pindah_halaman('quiz')
            else:
                st.error("Harap isi namamu dulu ya, kak! Biar lebih akrab. 😉")
    
    with col2:
        # --- FINAL CODE: MENGAMBIL GAMBAR DARI FILE LOKAL ---
        st.image(
            "gedung-saintek.jpg", # <-- YA, NAMA INI HARUS PERSIS SAMA DENGAN NAMA FILE GAMBAR KAKAK
            caption="Ilustrasi Gedung Fakultas Saintek Pilihanmu"
        )
        # ---------------------------------------------------

# =============================================================================
# --- HALAMAN 2: KUIS (Sudah Ya/Tidak dan Kotak) ---
# =============================================================================
def halaman_quiz():
    st.title(f"Oke, {st.session_state.nama}, Jawab 20 Pertanyaan Ini ya!")
    st.write("Pilih jawaban yang paling sesuai dengan dirimu.")
    
    with st.form("quiz_form"):
        jawaban_user = {}
        soal_acak = list(BANK_SOAL.items())
        
        col1, col2 = st.columns(2)

        with col1:
            for i in range(10):
                soal, jurusan = soal_acak[i]
                
                with st.container(border=True):
                    st.session_state[f"jurusan_soal_{i}"] = jurusan
                    jawaban_user[i] = st.radio(
                        f"**{i+1}.** {soal}",
                        options=["Ya", "Tidak"],
                        horizontal=True,
                        key=f"q_{i}"
                    )
                    st.write("") 

        with col2:
            for i in range(10, 20):
                soal, jurusan = soal_acak[i]
                
                with st.container(border=True):
                    st.session_state[f"jurusan_soal_{i}"] = jurusan
                    jawaban_user[i] = st.radio(
                        f"**{i+1}.** {soal}",
                        options=["Ya", "Tidak"],
                        horizontal=True,
                        key=f"q_{i}"
                    )
                    st.write("") 
        
        submitted = st.form_submit_button(
            "Selesai! Lihat Hasilnya 🚀", 
            type="primary", 
            use_container_width=True
        )
        
        if submitted:
            scores = {"Sistem Informasi": 0, "Sains Data": 0, "Biologi": 0, "Kimia": 0}
            map_skor = {"Ya": 2, "Tidak": 0} 
            
            for i, jawaban in jawaban_user.items():
                
                if st.session_state[f"jurusan_soal_{i}"] == "SI":
                    scores["Sistem Informasi"] += map_skor[jawaban]
                elif st.session_state[f"jurusan_soal_{i}"] == "SD":
                    scores["Sains Data"] += map_skor[jawaban]
                elif st.session_state[f"jurusan_soal_{i}"] == "BIO":
                    scores["Biologi"] += map_skor[jawaban]
                elif st.session_state[f"jurusan_soal_{i}"] == "KIM":
                    scores["Kimia"] += map_skor[jawaban]
            
            st.session_state.scores = scores
            pindah_halaman('hasil')

# =============================================================================
# --- HALAMAN 3: HASIL ---
# =============================================================================
def halaman_hasil():
    st.title(f"Ini Dia Hasil Analisis Minatmu, {st.session_state.nama}!")
    
    scores = st.session_state.scores
    
    if not scores:
        st.error("Oops, sepertinya ada masalah. Silakan ulangi tes.")
        if st.button("Ulangi Tes"):
            pindah_halaman('welcome')
        return

    total_max_skor = 10 
    persentase = {jurusan: (skor / total_max_skor) * 100 for jurusan, skor in scores.items()}
    
    jurusan_tertinggi = max(persentase, key=persentase.get)
    skor_tertinggi = persentase[jurusan_tertinggi]

    st.header(f"✨ Hasil Tertinggimu adalah... **{jurusan_tertinggi}**! ({skor_tertinggi:.0f}%) ✨")
    
    st.success(
        f"**{DESKRIPSI_JURUSAN[jurusan_tertinggi]['emoji']} {jurusan_tertinggi}**\n\n"
        f"{DESKRIPSI_JURUSAN[jurusan_tertinggi]['deskripsi']}"
    )
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Grafik Kecocokan Jurusan:")
        
        df_skor = pd.DataFrame.from_dict(
            persentase, 
            orient='index', 
            columns=['Persentase Kecocokan (%)']
        ).sort_values(by='Persentase Kecocokan (%)', ascending=False)
        
        st.bar_chart(df_skor)

    with col2:
        st.subheader("Deskripsi Singkat Jurusan Lainnya:")
        
        for jurusan, data in DESKRIPSI_JURUSAN.items():
            if jurusan != jurusan_tertinggi:
                with st.expander(f"{data['emoji']} {jurusan}"):
                    st.write(data['deskripsi'])
    
    st.divider()
    
    if st.button("Mau Coba Lagi? (Ulangi Tes)", use_container_width=True):
        keys_to_clear = ['nama', 'scores'] + [key for key in st.session_state if key.startswith('jurusan_soal_')]
        for key in keys_to_clear:
            if key in st.session_state:
                del st.session_state[key]
        pindah_halaman('welcome')

# =============================================================================
# --- MAIN APP ROUTER (Pengatur Halaman) ---
# =============================================================================
if st.session_state.page == 'welcome':
    halaman_welcome()
elif st.session_state.page == 'quiz':
    halaman_quiz()
elif st.session_state.page == 'hasil':
    halaman_hasil()

