🌐 **AI Network Troubleshooting Assistant**

**A. Deskripsi Project**

AI Network Troubleshooting Assistant adalah aplikasi berbasis Artificial Intelligence yang dirancang untuk membantu pengguna mencari informasi dan melakukan troubleshooting jaringan berdasarkan dokumentasi Cisco Routing & Switching.

Aplikasi ini menggunakan metode Retrieval Augmented Generation (RAG), yaitu menggabungkan pencarian dokumen dengan Large Language Model (LLM) sehingga jawaban yang diberikan berasal dari dokumen yang tersedia pada knowledge base.

Selain menghasilkan jawaban, sistem juga menampilkan referensi dokumen dan halaman sumber sehingga informasi dapat diverifikasi oleh pengguna.

---

**B. Tujuan Project**

Project ini dibuat untuk:

- Membantu mahasiswa memahami materi Cisco Routing & Switching.
- Mempermudah pencarian informasi pada dokumentasi Cisco.
- Mengimplementasikan konsep Natural Language Processing (NLP).
- Mengimplementasikan Retrieval Augmented Generation (RAG).
- Mengintegrasikan Large Language Model dengan dokumen eksternal.
- Menyediakan sistem tanya jawab berbasis dokumentasi.

---

**C. Fitur Utama**

1. AI Chatbot Berbasis LLM

2. Retrieval Augmented Generation (RAG)

3. Vector Database menggunakan FAISS

4. Similarity Search Dokumen

5. Referensi Dokumen Otomatis

6. PDF Viewer

7. Library Dokumentasi Cisco

8. Panduan Konfigurasi Jaringan

9. Filtering Pertanyaan Di Luar Domain Cisco

---

**D. Teknologi yang Digunakan**

Frontend

- Streamlit

Framework NLP / LLM

- LangChain
- LangGraph
- LangSmith

Large Language Model

- Llama 4 Scout
- Groq API

Vector Database

- FAISS

Embedding Model

- sentence-transformers/all-MiniLM-L6-v2

Dataset

Dokumentasi Cisco Routing & Switching (PDF)

---

**E. Konfigurasi API Key**

Buat file `.env` pada root project:

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

**F. Arsitektur Sistem**

User Question

↓

Embedding Query

↓

FAISS Similarity Search

↓

Dokumen Relevan

↓

Prompt + Context

↓

Groq Llama 4 Scout

↓

Generated Answer

↓

Reference Documents

---

**G. Cara Kerja Sistem**

1. Input Pertanyaan: Pengguna memasukkan pertanyaan melalui aplikasi.

2. Similarity Search: Pertanyaan dicocokkan dengan seluruh dokumen menggunakan FAISS.

3. Retrieval: Sistem mengambil dokumen yang paling relevan.

4. Context Building: Dokumen yang relevan digabung menjadi context.

5. Generation: Context dikirim ke model Llama 4 Scout.

6. Output: Sistem menampilkan jawaban beserta referensi dokumen yang digunakan.

---

**H. Struktur Project**

AI-Network-Troubleshooting-Assistant/

├── docs/

├── faiss_index/

├── images/

├── venv

├── .env

├── .gitignore

├── app.py

├── build_vector.py

├── README.md

└── requirements.txt

---

**I. Dataset**

Dataset yang digunakan berupa dokumentasi Cisco Routing & Switching.

Statistik Dataset:

- Total PDF : 13 File
- Total Halaman : 396 Halaman
- Total Chunk : 459 Chunk

Materi yang tersedia:

- Basic Device Configuration
- DHCPv4
- EtherChannel
- Inter-VLAN Routing
- SLAAC dan DHCPv6
- STP Concepts
- Switching Concepts
- VLAN
- 1.1.7 Lab-Basic Switch
- 3.4.6 Lab-Configure VLANs and Trunking
- 3.6.2 Lab-Implement VLANs and Trunking
- 4.3.8 Packet Tracer-Configure Layer 3 Switching and Inter-VLAN Routing
- 4.4.9 Packet Tracer-Trouleshoot Inter-VLAN Routing-Physical Mode

---

**J. Cara Menjalankan Project**

1. Install Dependency

    pip install -r requirements.txt

2. Tambahkan API Key

    - Buat file .env

    - GROQ_API_KEY=YOUR_API_KEY

3. Build Vector Database

    python build_vector.py

4. Jalankan Aplikasi

    streamlit run app.py

---

**K. Tampilan Aplikasi**

- Halaman Utama

    Tampilan utama aplikasi yang berisi Library, AI Assistant, Reference dan PDF Viewer.

    ![Homepage](images/homepage.png)

---

- Contoh Jawaban AI

    Contoh jawaban AI terhadap pertanyaan mengenai VLAN.

    ![Jawaban](images/vlan_answer.png)

---

- Referensi Dokumen

    Sistem menampilkan sumber dokumen yang digunakan untuk menghasilkan jawaban.

    ![Reference](images/reference.png)

---

- PDF Viewer

    Pengguna dapat membaca dokumen langsung dari aplikasi.

    ![PDF_Viewer](images/pdf_viewer.png)

---

- Library Dokumen

    Daftar seluruh dokumen Cisco yang tersedia pada knowledge base.

    ![Library](images/library.png)

---

- Build Vector Database

    Proses pembuatan vector database menggunakan FAISS.

    ![Build_Vector](images/build_vector.png)

---

- Pengujian Pertanyaan Di Luar Domain

    Sistem menolak pertanyaan yang tidak berkaitan dengan Cisco Routing & Switching.

    ![Out_Of_Scope](images/out_of_scope.png)

---

**L. Hasil Pengujian**

Contoh pertanyaan yang berhasil dijawab:

- Jelaskan tentang VLAN?
- Jelaskan fungsi STP.
- Bagaimana konfigurasi Inter VLAN Routing?

Hasil:

- Sistem berhasil menemukan dokumen yang relevan.

- Sistem berhasil menghasilkan jawaban berdasarkan dokumen.

- Sistem berhasil menampilkan referensi dokumen.

- Sistem berhasil menampilkan halaman sumber dokumen.

---

**M. Pengujian Out Of Scope**

Contoh pertanyaan:

Cara membuka akun SIKAD

Hasil:

- Sistem menolak pertanyaan di luar domain Cisco.

- Sistem tidak menghasilkan jawaban yang tidak memiliki sumber dokumentasi.

---

**N. Implementasi LangChain, LangGraph, dan LangSmith**

1. LangChain

    Digunakan untuk:

    -  Document Loader
    - Text Splitter
    - Prompt Management
    - Retrieval Process

2. LangGraph

    Digunakan sebagai representasi alur kerja sistem RAG yang terdiri dari proses retrieval dan generation.

3. LangSmith

    Digunakan untuk observasi, monitoring, dan evaluasi workflow LangChain selama proses pengembangan.

---

**O. Kesimpulan**

AI Network Troubleshooting Assistant berhasil dibangun menggunakan metode Retrieval Augmented Generation (RAG) dengan memanfaatkan LangChain, LangGraph, LangSmith, FAISS, dan Groq Llama 4 Scout.

Sistem mampu membantu pengguna memperoleh informasi Cisco Routing & Switching secara cepat, akurat, dan dapat diverifikasi melalui referensi dokumen yang ditampilkan.

Selain itu, sistem juga mampu membatasi jawaban hanya pada domain Cisco sehingga mengurangi kemungkinan munculnya jawaban yang tidak sesuai dengan sumber dokumentasi.

---

**Author**

Nama : Salsabillah Ramadhani

NPM : 233510313

Mata Kuliah : Natural Language Processing (NLP)

Tahun : 2026