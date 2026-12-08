from langchain_community.document_loaders import PyPDFLoader
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

from config import BASE_DIR, GEMINI_API_KEY_HR

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

PDF_PATH = BASE_DIR / "docs" / "HR.pdf"
PERSIST_DIR = BASE_DIR / "vectorstores" / "hr_db"


def build_hr_vectorstore():
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        google_api_key=GEMINI_API_KEY_HR
    )

    store = Chroma(
        persist_directory=str(PERSIST_DIR),
        embedding_function=embeddings
    )

    if store.get(limit=1)["ids"]:
        print("Loading existing HR Chroma DB...")
        return store

    print("Creating new HR Chroma DB...")
    pages = PyPDFLoader(str(PDF_PATH)).load()

    chunks = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    ).split_documents(pages)

    store.add_documents(chunks)
    return store