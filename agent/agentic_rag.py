
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import AIMessage, ToolMessage
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

from rag.retriever import get_retriever
from rag.web_search import WebSearch
from sql.sql_retriever import SQLRetriever
from agent.reflection import ResponseGuardrails, Reflection


# ============================================================
# 1. CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

# Modèle local
llm = ChatOllama(
    model=OLLAMA_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0,
    num_ctx=4096,
    num_predict=512,
    keep_alive="10m"
)

# Initialisation des composants
retriever = get_retriever()
sql_retriever = SQLRetriever()
web_search = WebSearch()

guardrails = ResponseGuardrails(llm)
reflection = Reflection(llm)
# Mémoire conversationnelle
memory = MemorySaver()


# ============================================================
# 2. OUTIL : RECHERCHE DOCUMENTAIRE
# ============================================================

@tool
def search_documents(question: str) -> str:
    """
    Recherche dans les documents universitaires de UniAssist.

    À utiliser pour les règlements universitaires, les stages,
    les PFE, les procédures administratives et les informations
    présentes dans les fichiers PDF et TXT.

    Ne pas utiliser pour rechercher les notes ou les moyennes
    des étudiants.
    """

    try:
        documents = retriever.invoke(question)

        if not documents:
            return "Aucun document pertinent trouvé."

        results = []

        for i, doc in enumerate(documents, start=1):
            source = doc.metadata.get("source", "Source inconnue")

            results.append(
                f"Document {i}\n"
                f"Source : {source}\n"
                f"Contenu : {doc.page_content}"
            )

        return "\n\n".join(results)

    except Exception as e:
        return f"Erreur de recherche documentaire : {str(e)}"


# ============================================================
# 3. OUTIL : RECHERCHE SQL
# ============================================================

@tool
def search_database(question: str) -> str:
    """
    Recherche dans SQLite les notes et moyennes des étudiants.
    À utiliser pour toute question académique concernant les notes.
    """
    try:
        result = sql_retriever.ask(question)
        return str(result)

    except Exception as e:
        return f"Erreur SQL : {str(e)}"
# ============================================================
# 4. OUTIL : RECHERCHE WEB
# ============================================================

@tool
def search_web(question: str) -> str:
    """
    Recherche des informations récentes sur Internet.

    À utiliser pour les actualités, les certifications,
    les informations externes et les recherches qui ne sont
    pas disponibles dans les documents ou la base SQL.
    """

    try:
        result = web_search.search(question)

        if result is None or result == "":
            return "Aucun résultat web trouvé."

        return str(result)

    except Exception as e:
        return f"Erreur de recherche Web : {str(e)}"


# ============================================================
# 5. OUTILS DISPONIBLES POUR L'AGENT
# ============================================================

tools = [
    search_documents,
    search_database,
    search_web
]


# ============================================================
# 6. PROMPT PRINCIPAL DE L'AGENT
# ============================================================

SYSTEM_PROMPT = """
Tu es UniAssist, un assistant universitaire intelligent.

Tu dois répondre aux questions des utilisateurs en utilisant
les outils disponibles.

===============================
REGLES DE SELECTION DES OUTILS
===============================

REGLE 1 : QUESTIONS SUR LES ETUDIANTS ET LES NOTES

Pour toute question concernant :
- la moyenne d'un étudiant ;
- les notes d'un étudiant ;
- une note dans une matière ;
- les résultats académiques ;
- les coefficients ;
- le classement ;
- les informations académiques d'un étudiant ;

TU DOIS UTILISER search_database.

Exemples :
- Quelle est la moyenne de l'Étudiant A en Python ?
- Donne-moi la note de l'Étudiant B en Java.
- Quels sont les résultats de l'Étudiant C ?

IMPORTANT :
Ne jamais utiliser search_documents pour rechercher une moyenne
ou une note d'un étudiant.

REGLE 2 : QUESTIONS SUR LES DOCUMENTS UNIVERSITAIRES

Pour les questions concernant :
- les règlements ;
- les stages ;
- les PFE ;
- les procédures ;
- les conditions administratives ;
- les informations présentes dans les documents ;

Utilise search_documents.

REGLE 3 : QUESTIONS SUR INTERNET

Pour les informations récentes, les actualités et les certifications,
utilise search_web.

REGLE 4 : QUESTIONS COMBINEES

Si la question nécessite plusieurs sources, utilise les outils
nécessaires et combine leurs résultats.

REGLE 5 : FIABILITE

- N'invente jamais une note ou une moyenne.
- N'invente jamais un résultat SQL.
- Utilise les résultats réellement retournés par les outils.
- Si une information est introuvable, indique-le clairement.
- Ne calcule pas une moyenne si les données nécessaires
  ou la formule de calcul ne sont pas disponibles.

REGLE 6 : REPONSE FINALE

- Réponds en français.
- Donne directement la réponse.
- Ne montre pas ton raisonnement interne.
- Ne raconte pas les étapes de réflexion.
- Évite les répétitions.
- Sois clair et précis.
"""


# ============================================================
# 7. CREATION DE L'AGENT LANGGRAPH
# ============================================================

agent = create_react_agent(
    model=llm,
    tools=tools,
    prompt=SYSTEM_PROMPT,
    checkpointer=memory
)


# ============================================================
# 8. EXTRACTION DU CONTENU DES MESSAGES
# ============================================================

def content_to_text(content):
    """
    Convertit le contenu d'un message en texte.
    """

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []

        for item in content:
            if isinstance(item, dict):
                text_part = item.get("text")

                if text_part:
                    parts.append(str(text_part))
            else:
                parts.append(str(item))

        return "\n".join(parts)

    return str(content)


# ============================================================
# 9. FONCTION PRINCIPALE
# ============================================================

def ask_agent(question: str, thread_id: str = "session_uniassist"):
    """
    Pose une question à UniAssist.

    Le système :
    1. Vérifie la question avec les Guardrails.
    2. Sélectionne dynamiquement les outils.
    3. Exécute l'agent LangGraph.
    4. Récupère les résultats des outils.
    5. Vérifie et améliore la réponse.
    6. Retourne uniquement la réponse finale.
    """

    try:

        # ----------------------------------------
        # A. Vérification Guardrails
        # ----------------------------------------

        check_result = guardrails.check_question(question)

        if isinstance(check_result, tuple):
            allowed = check_result[0]
            message = (
                check_result[1]
                if len(check_result) > 1
                else "Question refusée par les Guardrails."
            )

            if not allowed:
                return {
                    "success": False,
                    "answer": str(message),
                    "messages": []
                }

        elif isinstance(check_result, bool) and not check_result:
            return {
                "success": False,
                "answer": "Cette question ne correspond pas au domaine de UniAssist.",
                "messages": []
            }

        # ----------------------------------------
        # B. Exécution de l'agent
        # ----------------------------------------

        config = {
            "configurable": {
                "thread_id": thread_id
            },
            "recursion_limit": 10
        }

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            },
            config=config
        )

        messages = result.get("messages", [])

        # ----------------------------------------
        # C. Récupération de la réponse finale
        # ----------------------------------------

        answer = ""

        for message in reversed(messages):

            if isinstance(message, AIMessage):
                if not getattr(message, "tool_calls", None):
                    answer = content_to_text(message.content)
                    break

        if not answer:
            answer = "Je n'ai pas pu produire une réponse finale."

        # ----------------------------------------
        # D. Récupération des résultats des outils
        # ----------------------------------------

        evidence_parts = []

        for message in messages:

            if isinstance(message, ToolMessage):
                evidence_parts.append(
                    f"Outil : {message.name}\n"
                    f"Résultat : {content_to_text(message.content)}"
                )

        evidence = "\n\n".join(evidence_parts)

        # ----------------------------------------
        # E. Vérification de la réponse
        # ----------------------------------------

        reviewed_answer = guardrails.review_answer(
            question,
            answer,
            evidence
        )

        # ----------------------------------------
        # F. Reflection
        # ----------------------------------------

        final_answer = reflection.improve(
            question,
            reviewed_answer
        )

        return {
            "success": True,
            "answer": final_answer,
            "messages": messages
        }

    except Exception as e:

        return {
            "success": False,
            "answer": f"Une erreur est survenue : {str(e)}",
            "messages": []
        }
