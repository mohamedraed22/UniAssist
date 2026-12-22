
import re
import sqlite3
import unicodedata
from pathlib import Path


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "uniassist.db"

CC_WEIGHT = 0.40
EXAM_WEIGHT = 0.60


class SQLRetriever:

    def __init__(self):
        if not DB_PATH.exists():
            raise FileNotFoundError(
                f"Base de données introuvable : {DB_PATH}"
            )

    # ========================================================
    # NORMALISATION
    # ========================================================

    def normalize(self, text):
        text = text.lower().strip()
        text = text.replace("’", "'")

        text = unicodedata.normalize("NFD", text)
        text = "".join(
            c for c in text
            if unicodedata.category(c) != "Mn"
        )

        text = re.sub(r"[?.!,;:]+$", "", text)
        return text.strip()

    # ========================================================
    # CONNEXION
    # ========================================================

    def connect(self):
        connection = sqlite3.connect(
            f"file:{DB_PATH.as_posix()}?mode=ro",
            uri=True
        )
        connection.row_factory = sqlite3.Row
        return connection

    # ========================================================
    # REQUETE COMMUNE
    # ========================================================

    def base_query(self):
        return """
            SELECT
                e.id AS student_id,
                e.nom,
                e.prenom,
                e.email,
                m.id AS module_id,
                m.nom AS module,
                m.coefficient,
                n.note_cc,
                n.note_examen,

                CASE
                    WHEN n.note_cc IS NOT NULL
                     AND n.note_examen IS NOT NULL
                    THEN ROUND(
                        ? * n.note_cc + ? * n.note_examen,
                        2
                    )
                    ELSE NULL
                END AS moyenne

            FROM notes n

            INNER JOIN etudiants e
                ON n.student_id = e.id

            INNER JOIN modules m
                ON n.module_id = m.id
        """

    # ========================================================
    # RECHERCHE ETUDIANT + MODULE
    # ========================================================

    def get_student_module(self, student_name, module_name):

        student_name = self.normalize(student_name)
        module_name = self.normalize(module_name)

        sql = self.base_query() + """
            WHERE
                (
                    LOWER(
                        COALESCE(e.prenom, '') || ' ' ||
                        COALESCE(e.nom, '')
                    ) LIKE ?

                    OR LOWER(
                        COALESCE(e.nom, '') || ' ' ||
                        COALESCE(e.prenom, '')
                    ) LIKE ?
                )
                AND LOWER(m.nom) LIKE ?

            ORDER BY e.nom, e.prenom
        """

        connection = self.connect()

        try:
            return connection.execute(
                sql,
                (
                    CC_WEIGHT,
                    EXAM_WEIGHT,
                    f"%{student_name}%",
                    f"%{student_name}%",
                    f"%{module_name}%"
                )
            ).fetchall()

        finally:
            connection.close()

    # ========================================================
    # FORMATAGE
    # ========================================================

    def format_grade(self, row):

        moyenne = row["moyenne"]

        if moyenne is None:
            moyenne_text = "Non calculable"
        else:
            moyenne_text = f"{moyenne}/20"

        return (
            f"Étudiant : {row['prenom']} {row['nom']}\n"
            f"Module : {row['module']}\n"
            f"Note CC : {row['note_cc']}\n"
            f"Note examen : {row['note_examen']}\n"
            f"Moyenne : {moyenne_text}"
        )

    # ========================================================
    # MOYENNE D'UN ETUDIANT
    # ========================================================

    def get_student_average(self, question):

        text = self.normalize(question)

        pattern = (
            r"moyennes?\s+(?:de\s+|d['’]\s*)"
            r"(.+?)\s+"
            r"(?:en|dans le module)\s+"
            r"(.+?)$"
        )

        match = re.search(pattern, text)

        if not match:
            return None

        student = match.group(1).strip(" '\"")
        module = match.group(2).strip(" '\"")

        rows = self.get_student_module(student, module)

        if not rows:
            return (
                f"Aucune moyenne trouvée pour {student} "
                f"dans le module {module}."
            )

        return "\n\n".join(
            self.format_grade(row) for row in rows
        )

    # ========================================================
    # NOTES D'UN ETUDIANT
    # ========================================================

    def get_student_grades(self, question):

        text = self.normalize(question)

        pattern = (
            r"notes?\s+(?:de\s+|d['’]\s*)"
            r"(.+?)\s+"
            r"(?:en|dans le module)\s+"
            r"(.+?)$"
        )

        match = re.search(pattern, text)

        if not match:
            return None

        student = match.group(1).strip(" '\"")
        module = match.group(2).strip(" '\"")

        rows = self.get_student_module(student, module)

        if not rows:
            return (
                f"Aucune note trouvée pour {student} "
                f"dans le module {module}."
            )

        return "\n\n".join(
            self.format_grade(row) for row in rows
        )

    # ========================================================
    # TOUTES LES NOTES
    # ========================================================

    def get_all_grades(self):

        sql = self.base_query() + """
            ORDER BY e.nom, e.prenom, m.nom
            LIMIT 100
        """

        connection = self.connect()

        try:
            rows = connection.execute(
                sql,
                (CC_WEIGHT, EXAM_WEIGHT)
            ).fetchall()

            if not rows:
                return "Aucune note disponible."

            return "\n\n--------------------\n\n".join(
                self.format_grade(row)
                for row in rows
            )

        finally:
            connection.close()

    # ========================================================
    # MEILLEURE MOYENNE
    # ========================================================

    def get_best_student(self, question):

        text = self.normalize(question)

        pattern = (
            r"(?:meilleure|meilleur)\s+"
            r"(?:note|moyenne)\s+"
            r"(?:en|dans le module)\s+(.+?)$"
        )

        match = re.search(pattern, text)

        if not match:
            return None

        module = match.group(1).strip(" '\"")

        sql = self.base_query() + """
            WHERE LOWER(m.nom) LIKE ?
              AND n.note_cc IS NOT NULL
              AND n.note_examen IS NOT NULL
            ORDER BY moyenne DESC
            LIMIT 1
        """

        connection = self.connect()

        try:
            row = connection.execute(
                sql,
                (
                    CC_WEIGHT,
                    EXAM_WEIGHT,
                    f"%{module}%"
                )
            ).fetchone()

            if not row:
                return f"Aucune note trouvée dans {module}."

            return (
                "Meilleur étudiant :\n\n"
                + self.format_grade(row)
            )

        finally:
            connection.close()

    # ========================================================
    # COMPARAISON DE DEUX ETUDIANTS
    # ========================================================

    def compare_students(self, question):

        text = self.normalize(question)

        pattern = (
            r"moyennes?\s+(?:de\s+|d['’]\s*)"
            r"(.+?)\s+"
            r"(?:et|avec)\s+"
            r"(.+?)\s+"
            r"(?:en|dans le module)\s+"
            r"(.+?)$"
        )

        match = re.search(pattern, text)

        if not match:
            return None

        student1 = match.group(1).strip(" '\"")
        student2 = match.group(2).strip(" '\"")
        module = match.group(3).strip(" '\"")

        rows1 = self.get_student_module(student1, module)
        rows2 = self.get_student_module(student2, module)

        if not rows1 or not rows2:
            return (
                "Impossible de comparer les deux étudiants. "
                "Vérifie les noms et le module."
            )

        row1 = rows1[0]
        row2 = rows2[0]

        result = (
            "COMPARAISON DES ÉTUDIANTS\n\n"
            + self.format_grade(row1)
            + "\n\n--------------------\n\n"
            + self.format_grade(row2)
        )

        if (
            row1["moyenne"] is not None
            and row2["moyenne"] is not None
        ):

            difference = round(
                abs(row1["moyenne"] - row2["moyenne"]),
                2
            )

            if row1["moyenne"] > row2["moyenne"]:
                winner = f"{row1['prenom']} {row1['nom']}"
            elif row2["moyenne"] > row1["moyenne"]:
                winner = f"{row2['prenom']} {row2['nom']}"
            else:
                winner = "Égalité"

            result += (
                f"\n\nMeilleur résultat : {winner}"
                f"\nDifférence : {difference} points"
            )

        return result

    # ========================================================
    # ROUTEUR SQL
    # ========================================================

    def ask(self, question):

        if not question or not question.strip():
            return "Veuillez saisir une question."

        text = self.normalize(question)

        # Comparaison
        if "compare" in text or "comparer" in text:
            result = self.compare_students(question)
            if result is not None:
                return result

        # Meilleur étudiant
        if (
            "meilleure note" in text
            or "meilleure moyenne" in text
            or "meilleur etudiant" in text
        ):
            result = self.get_best_student(question)
            if result is not None:
                return result

        # Toutes les notes
        if (
            "tous les etudiants" in text
            or "toutes les notes" in text
            or "liste des notes" in text
        ):
            return self.get_all_grades()

        # Moyenne
        if "moyenne" in text:
            result = self.get_student_average(question)
            if result is not None:
                return result

        # Notes individuelles
        if "note" in text:
            result = self.get_student_grades(question)
            if result is not None:
                return result

        return (
            "Question SQL non reconnue.\n"
            "Exemples :\n"
            "- Quelle est la moyenne de l'Étudiant A en Python ?\n"
            "- Quelle est la note de l'Étudiant B en Python ?\n"
            "- Compare la moyenne de l'Étudiant A et l'Étudiant B en Python.\n"
            "- Donne-moi les notes de tous les étudiants.\n"
            "- Quel étudiant a obtenu la meilleure note en Python ?"
        )
