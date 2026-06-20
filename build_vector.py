from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
import os

# ==================================================
# LOAD PDF
# ==================================================

print("=" * 50)
print("MEMBACA PDF...")
print("=" * 50)

loader = PyPDFDirectoryLoader("docs")

documents = loader.load()

print(f"Total halaman ditemukan : {len(documents)}")

# ==================================================
# TAMBAHKAN INFO HALAMAN KE CONTENT
# ==================================================

enhanced_docs = []

for doc in documents:

    source = os.path.basename(
        doc.metadata.get("source", "Unknown")
    )

    page = doc.metadata.get("page", 0)

    enhanced_text = f"""
Nama File : {source}
Halaman : {page}

====================

{doc.page_content}
"""

    enhanced_docs.append(
        Document(
            page_content=enhanced_text,
            metadata={
                "source": doc.metadata.get("source"),
                "page": page
            }
        )
    )

# ==================================================
# CHUNKING
# ==================================================

print("=" * 50)
print("MEMBUAT CHUNK...")
print("=" * 50)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=150,
    separators=[
        "\n\n",
        "\n",
        ". ",
        " ",
        ""
    ]
)

texts = text_splitter.split_documents(
    enhanced_docs
)

print(f"Total chunk : {len(texts)}")

# ==================================================
# EMBEDDING
# ==================================================

print("=" * 50)
print("LOAD EMBEDDING MODEL...")
print("=" * 50)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# ==================================================
# BUILD VECTORSTORE
# ==================================================

print("=" * 50)
print("MEMBUAT FAISS INDEX...")
print("=" * 50)

vectorstore = FAISS.from_documents(
    texts,
    embeddings
)

# ==================================================
# SAVE
# ==================================================

vectorstore.save_local(
    "faiss_index"
)

print("=" * 50)
print("SELESAI")
print(f"Jumlah Chunk : {len(texts)}")
print("Database tersimpan pada folder faiss_index")
print("=" * 50)
