
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from rag.retriever import get_retriever


load_dotenv()


class ClassicRAG:

    def __init__(self):

        model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        )

        self.llm = ChatGroq(
            model=model,
            temperature=0
        )

        self.retriever = get_retriever()

    def ask(self, question):

        documents = self.retriever.invoke(question)

        if not documents:
            return {
                "answer": "Aucune information pertinente trouvée.",
                "sources": []
            }

        context = "\n\n".join(
            f"Source : {doc.metadata.get('source', 'inconnue')}\n"
            f"Contenu : {doc.page_content}"
            for doc in documents
        )

        prompt = f"""
Tu es UniAssist, un assistant universitaire.

Réponds à la question uniquement avec
les informations du contexte fourni.

Règles :
- Ne fabrique aucune information.
- Si le contexte ne contient pas la réponse,
  indique que l'information est introuvable.
- Réponds en français.
- Cite les documents utilisés.

CONTEXTE :
{context}

QUESTION :
{question}

RÉPONSE :
"""

        response = self.llm.invoke(prompt)

        sources = list({
            doc.metadata.get("source", "inconnue")
            for doc in documents
        })

        return {
            "answer": response.content,
            "sources": sources
        }


if __name__ == "__main__":

    rag = ClassicRAG()

    result = rag.ask(
        "Quelles sont les conditions de validation de l'année ?"
    )

    print("\nRÉPONSE :")
    print(result["answer"])

    print("\nSOURCES :")
    for source in result["sources"]:
        print("-", source)
