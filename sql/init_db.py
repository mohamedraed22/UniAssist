
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "uniassist.db"


def create_database():

    connection = sqlite3.connect(DB_PATH)

    # Activer les clés étrangères
    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    # Table des étudiants
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS etudiants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prenom TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    # Table des modules
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS modules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            coefficient REAL NOT NULL
        )
    """)

    # Table des notes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            module_id INTEGER NOT NULL,
            note_cc REAL NOT NULL,
            note_examen REAL NOT NULL,

            FOREIGN KEY (student_id)
                REFERENCES etudiants(id),

            FOREIGN KEY (module_id)
                REFERENCES modules(id)
        )
    """)

    # Insérer les étudiants
    cursor.executemany("""
        INSERT OR IGNORE INTO etudiants
        (nom, prenom, email)
        VALUES (?, ?, ?)
    """, [
        ("Démo", "Étudiant A", "student-a@example.invalid"),
        ("Démo", "Étudiant B", "student-b@example.invalid"),
        ("Démo", "Étudiant C", "student-c@example.invalid"),
        ("Démo", "Étudiant D", "student-d@example.invalid"),
        ("Démo", "Étudiant E", "student-e@example.invalid")
    ])

    # Insérer les modules
    cursor.executemany("""
        INSERT INTO modules (nom, coefficient)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM modules WHERE nom = ?
        )
    """, [
        ("Python", 2, "Python"),
        ("Machine Learning", 3, "Machine Learning"),
        ("Bases de données", 2, "Bases de données"),
        ("Deep Learning", 3, "Deep Learning")
    ])

    # Insérer les notes
    cursor.executemany("""
        INSERT INTO notes
        (student_id, module_id, note_cc, note_examen)
        SELECT ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM notes
            WHERE student_id = ? AND module_id = ?
        )
    """, [
        (1, 1, 12, 14, 1, 1),
        (1, 2, 14, 16, 1, 2),
        (1, 3, 16, 15, 1, 3),
        (2, 1, 11, 13, 2, 1),
        (2, 2, 13, 14, 2, 2),
        (2, 3, 14, 12, 2, 3),
        (3, 1, 8, 10, 3, 1),
        (3, 2, 10, 11, 3, 2),
        (3, 3, 11, 13, 3, 3),
        (4, 1, 15, 16, 4, 1),
        (4, 2, 16, 17, 4, 2),
        (4, 3, 14, 15, 4, 3),
        (5, 1, 12, 11, 5, 1),
        (5, 2, 13, 12, 5, 2),
        (5, 3, 10, 14, 5, 3)
    ])

    connection.commit()
    connection.close()

    print("Base SQL créée avec succès !")
    print(f"Emplacement : {DB_PATH}")


if __name__ == "__main__":
    create_database()
