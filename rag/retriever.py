
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings


load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
CHROMA_DIR = BASE_DIR / "chroma_db"

EMBED_MODEL = os.getenv(
    "OLLAMA_EMBED_MODEL",
    "nomic-embed-text:latest"
)

BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)


def get_retriever():

    if not CHROMA_DIR.exists():
        raise FileNotFoundError(
            "Base ChromaDB introuvable. "
            "Exécute d'abord : python -m rag.ingest"
        )

    embeddings = OllamaEmbeddings(
        model=EMBED_MODEL,
        base_url=BASE_URL
    )

    vectorstore = Chroma(
        collection_name="uniassist_documents",
        persist_directory=str(CHROMA_DIR),
        embedding_function=embeddings
    )

    return vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )
