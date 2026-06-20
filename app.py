import streamlit as st
from dotenv import load_dotenv
import os
import glob
import base64
import re

from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# ==================================================
# PAGE CONFIG
# ==================================================
st.set_page_config(
    page_title="AI-Network-Troubleshooting-Assistant",
    page_icon="🌐",
    layout="wide"
)

# ==================================================
# CUSTOM CSS
# ==================================================
st.markdown("""
<style>

.stApp{
    background-color:#0b0f17;
    color:#e2e8f0;
}

div.card-box{
    background-color:#111622;
    border:1px solid #1e293b;
    border-radius:12px;
    padding:20px;
    margin-bottom:15px;
}

h1,h2,h3{
    color:#00d4ff !important;
    font-family:monospace;
}

.stButton>button{
    width:100%;
    border:1px solid #00d4ff;
    color:#00d4ff;
    background:transparent;
    border-radius:8px;
    padding:10px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#00d4ff;
    color:#0b0f17;
    box-shadow:0 0 10px #00d4ff;
}

div.element-container button[kind="secondary"]{
    background:transparent !important;
    color:#e2e8f0 !important;
    border:none !important;
    padding:4px 0px !important;
    text-align:left !important;
    justify-content:flex-start !important;
    font-size:14px !important;
}

div.element-container button[kind="secondary"]:hover{
    color:#00d4ff !important;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# LOAD ENV
# ==================================================
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# ==================================================
# LOAD MODEL & VECTORSTORE
# ==================================================
@st.cache_resource
def init_models():

    llm = ChatGroq(
        groq_api_key=api_key,
        model_name="meta-llama/llama-4-scout-17b-16e-instruct"
    )

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return llm, embeddings, vectorstore


llm, embeddings, vectorstore = init_models()

# ==================================================
# LOAD PDF FILES
# ==================================================
pdf_files = sorted(
    glob.glob("docs/*.pdf")
)

left_docs = []
right_docs = []

for file_path in pdf_files:

    filename = os.path.basename(file_path)

    if re.match(r'^\d', filename):
        right_docs.append(file_path)
    else:
        left_docs.append(file_path)

# ==================================================
# SESSION STATE
# ==================================================
if "active_pdf" not in st.session_state:
    st.session_state.active_pdf = (
        pdf_files[0] if pdf_files else None
    )

if "ai_response" not in st.session_state:
    st.session_state.ai_response = None

if "ai_references" not in st.session_state:
    st.session_state.ai_references = []

# ==================================================
# HEADER
# ==================================================
st.markdown(
    "<h1>🌐 AI-NETWORK-TROUBLESHOOTING-ASSISTANT</h1>",
    unsafe_allow_html=True
)

st.markdown("---")

# ==================================================
# LAYOUT
# ==================================================
col_left, col_center, col_right = st.columns(
    [3,6,3]
)

# ==================================================
# LEFT PANEL
# ==================================================
with col_left:

    st.markdown(
        "<div class='card-box'><h3>📖 Knowledge Base Utama</h3>",
        unsafe_allow_html=True
    )

    if left_docs:

        for idx, file_path in enumerate(left_docs):

            filename = os.path.basename(
                file_path
            ).replace(".pdf","")

            if st.button(
                f"🔹 {filename}",
                key=f"left_{idx}"
            ):
                st.session_state.active_pdf = file_path

    else:
        st.info("Tidak ada file teori.")

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

# ==================================================
# CENTER PANEL
# ==================================================
with col_center:

    st.markdown(
        "<h3>🤖 AI Network Assistant</h3>",
        unsafe_allow_html=True
    )

    with st.form(
        key="chat_form",
        clear_on_submit=False
    ):

        question = st.text_input(
            "Inputkan Pertanyaan:"
        )

        search = st.form_submit_button(
            "Jawab"
        )


    # ==================================================
    # PROSES RAG
    # ==================================================
    if search:

        if question.strip() == "":

            st.warning(
                "Silakan masukkan pertanyaan."
            )

        else:

            with st.spinner(
                "🔍 Sedang mencari referensi..."
            ):

                docs_with_score = (
                    vectorstore.similarity_search_with_score(
                        question,
                        k=10
                    )
                )

                if len(docs_with_score) == 0:

                    st.error(
                        "Database kosong atau dokumen tidak ditemukan."
                    )

                else:

                    best_score = docs_with_score[0][1]

                    THRESHOLD = 1.5

                    if best_score < THRESHOLD:

                        context = ""

                        references = []
                        seen = set()

                        for doc, score in docs_with_score:

                            context += (
                                doc.page_content[:1200]
                            )

                            context += "\n\n"

                            source = os.path.basename(
                                doc.metadata.get(
                                    "source",
                                    "Unknown"
                                )
                            )

                            page = doc.metadata.get(
                                "page",
                                "0"
                            ) + 1

                            key = (
                                source,
                                page
                            )

                            if key not in seen:

                                seen.add(key)

                                references.append(
                                    f"📄 {source} | Halaman {page}"
                                )

                        prompt = f"""
Anda adalah AI Network Troubleshooting Assistant.

ATURAN:

1. Jawab hanya berdasarkan context yang diberikan.
2. Jangan menggunakan pengetahuan di luar context.
3. Jika informasi tidak ditemukan, jawab:

Maaf, informasi tersebut tidak ditemukan dalam dokumen Cisco yang tersedia.

4. Gunakan bahasa Indonesia yang mudah dipahami.
5. Format jawaban menyesuaikan jenis pertanyaan.

Jika pertanyaan berupa:
- Konsep → jelaskan konsepnya.
- Konfigurasi → jelaskan fungsi konfigurasi dan tampilkan command.
- Troubleshooting → tampilkan penyebab dan solusi.
- Perintah Cisco → jelaskan fungsi command dan contoh penggunaannya.

CONTEXT:
{context}

PERTANYAAN:
{question}

JAWABAN:
"""

                        response = llm.invoke(
                            prompt
                        )

                        st.session_state.ai_response = (
                            response.content
                        )

                        st.session_state.ai_references = (
                            references
                        )

                    else:

                        st.error(
                            "Maaf, informasi tersebut tidak ditemukan dalam dokumen Cisco yang tersedia.")

# ==================================================
# HASIL JAWABAN AI
# ==================================================
if st.session_state.ai_response:

    st.markdown("## ✅ Jawaban AI")

    st.success(
        st.session_state.ai_response
    )

    if st.session_state.ai_references:

        with st.expander(
            "📂 Referensi Dokumen"
        ):

            for ref in st.session_state.ai_references:
                st.write(ref)


    # ==================================================
    # PDF VIEWER
    # ==================================================
    st.markdown("<hr>", unsafe_allow_html=True)

    if (
        st.session_state.active_pdf
        and
        os.path.exists(
            st.session_state.active_pdf
        )
    ):

        current_file = os.path.basename(
            st.session_state.active_pdf
        )

        st.markdown(
            f"""
            <h3>
            📚 Membaca Dokumen:
            <span style='color:#00d4ff'>
            {current_file}
            </span>
            </h3>
            """,
            unsafe_allow_html=True
        )

        with open(
            st.session_state.active_pdf,
            "rb"
        ) as f:

            pdf_bytes = f.read()

        base64_pdf = (
            base64.b64encode(
                pdf_bytes
            ).decode("utf-8")
        )

        pdf_display = f"""
        <iframe
            src="data:application/pdf;base64,{base64_pdf}"
            width="100%"
            height="650"
            type="application/pdf">
        </iframe>
        """

        st.markdown(
            pdf_display,
            unsafe_allow_html=True
        )

    else:

        st.info(
            "Pilih dokumen untuk ditampilkan."
        )

# ==================================================
# RIGHT PANEL
# ==================================================
with col_right:

    st.markdown(
        "<div class='card-box'><h3>⚙️ Panduan Konfigurasi Jaringan</h3>",
        unsafe_allow_html=True
    )

    if right_docs:

        for idx, file_path in enumerate(
            right_docs
        ):

            filename = os.path.basename(
                file_path
            ).replace(".pdf","")

            if st.button(
                f"🔸 {filename}",
                key=f"right_{idx}"
            ):
                st.session_state.active_pdf = file_path

    else:

        st.info(
            "Tidak ada file konfigurasi."
        )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )
