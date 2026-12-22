
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "uniassist.db"

connection = sqlite3.connect(DB_PATH)

query = """
SELECT
    e.prenom,
    e.nom,
    m.nom AS module,
    ROUND(0.4 * n.note_cc + 0.6 * n.note_examen, 2) AS moyenne
FROM notes n
JOIN etudiants e ON n.student_id = e.id
JOIN modules m ON n.module_id = m.id
ORDER BY e.id, m.id
"""

cursor = connection.cursor()
cursor.execute(query)

for row in cursor.fetchall():
    print(row)

connection.close()
