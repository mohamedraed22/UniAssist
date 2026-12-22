
import shutil
from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from dotenv import load_dotenv
import os


load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = BASE_DIR / "data" / "documents"
CHROMA_DIR = BASE_DIR / "chroma_db"

EMBED_MODEL = os.getenv(
    "OLLAMA_EMBED_MODEL",
    "nomic-embed-text:latest"
)

BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)


def ingest_documents():

    print("=== UNIASSSIST : INGESTION DOCUMENTAIRE ===")

    # 1. Vérifier le dossier des documents
    if not DOCUMENTS_DIR.exists():
        raise FileNotFoundError(
            f"Dossier introuvable : {DOCUMENTS_DIR}"
        )

    # 2. Charger les documents Markdown et TXT
    documents = []

    files = (
        list(DOCUMENTS_DIR.rglob("*.md"))
        + list(DOCUMENTS_DIR.rglob("*.txt"))
    )

    if not files:
        raise ValueError(
            "Aucun fichier .md ou .txt trouvé."
        )

    for file in files:

        loader = TextLoader(
            str(file),
            encoding="utf-8"
        )

        loaded = loader.load()

        for doc in loaded:
            doc.metadata["source"] = str(
                file.relative_to(DOCUMENTS_DIR)
            )

        documents.extend(loaded)

    print(f"Documents chargés : {len(files)}")

    # 3. Découper les documents
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    print(f"Chunks créés : {len(chunks)}")

    # 4. Initialiser les embeddings Ollama
    embeddings = OllamaEmbeddings(
        model=EMBED_MODEL,
        base_url=BASE_URL
    )

    # 5. Supprimer l'ancienne base vectorielle
    # nécessaire pour éviter de mélanger deux modèles
    if CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)

    # 6. Créer la nouvelle base ChromaDB
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR),
        collection_name="uniassist_documents"
    )

    print("Ingestion terminée avec succès !")
    print(f"Base ChromaDB : {CHROMA_DIR}")


if __name__ == "__main__":
    ingest_documents()
