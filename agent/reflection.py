
import unicodedata


class ResponseGuardrails:

    def __init__(self, llm):
        self.llm = llm

    def normalize(self, text):

        text = text.lower()

        text = unicodedata.normalize(
            "NFD",
            text
        )

        return "".join(
            char for char in text
            if unicodedata.category(char) != "Mn"
        )

    def check_question(self, question):

        question = self.normalize(question)

        blocked_keywords = [
            "recette de pizza",
            "recette de cuisine",
            "comment cuisiner",
            "blague",
            "paroles de chanson"
        ]

        if any(word in question for word in blocked_keywords):
            return False

        allowed_keywords = [
            "etudiant", "etudiants",
            "note", "notes",
            "moyenne", "moyennes",
            "module", "modules",
            "python", "java",
            "stage", "stages",
            "pfe", "soutenance",
            "universite", "universitaire",
            "validation", "reglement",
            "certification", "certifications",
            "microsoft", "google",
            "intelligence artificielle",
            "data science", "machine learning",
            "deep learning", "big data",
            "cloud", "mlops",
            "formation", "inscription",
            "examen", "examens",
            "rapport", "diplome",
            "developpement logiciel"
        ]

        return any(
            word in question
            for word in allowed_keywords
        )

    def review_answer(self, question, answer, evidence=""):

        prompt = f"""
Tu es le vérificateur de réponses de UniAssist.

QUESTION :
{question}

REPONSE INITIALE :
{answer}

RESULTATS REELS DES OUTILS :
{evidence}

REGLES :
- Vérifie la réponse avec les résultats des outils.
- Utilise les résultats SQL lorsqu'ils existent.
- Ne fabrique aucune note ou moyenne.
- Conserve les valeurs numériques exactes.
- Ne prétends pas qu'une donnée est absente si elle existe.
- Si les données sont insuffisantes, explique-le.
- Conserve les sources et les URL.
- Réponds en français.
- Ne montre pas ton raisonnement interne.
- Retourne uniquement la réponse finale.
"""

        response = self.llm.invoke(prompt)

        return response.content.strip()


class Reflection:

    def __init__(self, llm):
        self.llm = llm

    def improve(self, question, answer):

        prompt = f"""
Tu es le module Reflection de UniAssist.

QUESTION :
{question}

REPONSE VERIFIEE :
{answer}

Améliore uniquement la formulation.

REGLES :
- Conserve toutes les informations exactes.
- Ne modifie aucune valeur numérique.
- Ne change aucune note ni moyenne.
- Ne supprime pas les sources ou URL.
- N'invente aucune information.
- Réponds en français.
- Sois clair et concis.
- Ne montre pas ton raisonnement interne.
- Retourne uniquement la réponse finale.
"""

        response = self.llm.invoke(prompt)

        return response.content.strip()
