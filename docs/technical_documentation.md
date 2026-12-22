
# UniAssist – Documentation technique

## 1. Introduction

Cette documentation présente les aspects techniques du projet UniAssist.

Le système repose sur Python, LangChain, LangGraph, Ollama et plusieurs outils de récupération de données.

L'objectif est de construire un assistant universitaire capable de récupérer, analyser et exploiter des informations provenant de différentes sources.

## 2. Environnement de développement

### Langage

- Python

### Frameworks et bibliothèques

- Streamlit
- LangChain
- LangGraph
- langchain-ollama
- langchain-chroma
- ChromaDB
- SQLite
- Tavily

### Modèles utilisés

- LLM : llama3.1:8b
- Embeddings : nomic-embed-text:latest

### Serveur local

Ollama est utilisé pour exécuter les modèles localement.

Adresse du serveur :

http://localhost:11434

## 3. Organisation du projet

```text
Uniassest/
│
├── agent/
│   ├── agentic_rag.py
│   └── reflection.py
│
├── rag/
│   ├── ingest.py
│   └── retriever.py
│
├── sql/
│   ├── init_db.py
│   └── sql_retriever.py
│
├── data/
│   └── documents/
│
├── docs/
│   ├── architecture.md
│   ├── technical_documentation.md
│   └── tests_and_results.md
│
├── app.py
├── .env.example
├── .gitignore
└── README.md
```

La base SQLite et l'index ChromaDB sont générés localement lors de l'installation et ne sont pas publiés. `sql/init_db.py` crée une base de démonstration avec des données anonymisées.

## 4. Module Agentic RAG

Le fichier `agent/agentic_rag.py` contient la logique principale de l'agent.

Il utilise :

- ChatOllama pour communiquer avec le modèle.
- LangGraph pour orchestrer les interactions.
- Les outils de recherche documentaire, SQL et Web.
- MemorySaver pour conserver le contexte conversationnel.

### Les outils disponibles

#### search_documents

Permet de rechercher des informations dans les documents universitaires à l'aide de ChromaDB.

#### search_database

Permet d'interroger la base de données SQLite pour récupérer des informations structurées.

#### search_web

Permet de rechercher des informations sur Internet avec Tavily.

## 5. Module RAG documentaire

Le module `rag/` est responsable de la recherche documentaire.

### Étape 1 : Ingestion

Le fichier `ingest.py` permet de :

- Charger les documents.
- Découper les documents en chunks.
- Générer les embeddings.
- Enregistrer les vecteurs dans ChromaDB.

### Étape 2 : Recherche

Le fichier `retriever.py` permet de rechercher les passages les plus pertinents.

La recherche utilise :

- ChromaDB.
- Le modèle d'embedding Nomic.
- Une recherche par similarité.
- Une récupération des 4 fragments les plus pertinents (Top 4).

## 6. Module SQL

Le fichier `sql/sql_retriever.py` permet d'accéder aux données académiques.

### Structure de la base de données

#### Table etudiants

| Champ | Type |
|---|---|
| id | INTEGER |
| nom | TEXT |
| prenom | TEXT |
| email | TEXT |

#### Table modules

| Champ | Type |
|---|---|
| id | INTEGER |
| nom | TEXT |
| coefficient | REAL |

#### Table notes

| Champ | Type |
|---|---|
| id | INTEGER |
| student_id | INTEGER |
| module_id | INTEGER |
| note_cc | REAL |
| note_examen | REAL |

### Calcul de la moyenne

La moyenne d'un étudiant dans un module est calculée selon la formule :

Moyenne = (0.4 × Note CC) + (0.6 × Note Examen).

Le module permet également de comparer les résultats de plusieurs étudiants.

## 7. Recherche Web

Le système utilise Tavily pour rechercher des informations externes.

Cette fonctionnalité permet notamment de répondre à des questions concernant :

- Les actualités en intelligence artificielle.
- Les nouvelles technologies.
- Les compétences demandées sur le marché.
- Les informations récentes.

Une clé API Tavily doit être configurée dans le fichier local `.env`, créé à partir de `.env.example`. Ce fichier local n'est pas publié.

## 8. Mémoire conversationnelle

MemorySaver est utilisé pour conserver l'état des conversations.

Chaque conversation utilise un identifiant unique appelé `thread_id`.

Cela permet à l'agent de prendre en compte les échanges précédents dans une même conversation.

## 9. Guardrails et Reflection

### Guardrails

Les Guardrails représentent un mécanisme de contrôle des questions et des réponses.

Ils permettent notamment de limiter les réponses hors sujet et de contrôler les informations fournies.

### Reflection

Reflection permet au système de réexaminer une réponse avant de la retourner à l'utilisateur.

L'objectif est d'améliorer la cohérence et la pertinence des réponses.

## 10. Interface utilisateur

L'interface est développée avec Streamlit.

Elle propose :

- Une interface sombre personnalisée.
- Un espace de discussion.
- Un historique des conversations.
- La création de nouvelles conversations.
- Un affichage des réponses de l'agent.

## 11. Installation et exécution

### Prérequis

- Python installé.
- Ollama installé.
- Les modèles nécessaires téléchargés.
- Une clé API Tavily.

### Installation des dépendances

```bash
pip install -r requirements.txt
```

### Téléchargement des modèles

```bash
ollama pull llama3.1:8b
ollama pull nomic-embed-text:latest
```

### Configuration du fichier .env

Copier `.env.example` vers `.env`, puis renseigner une clé Tavily personnelle :

```powershell
Copy-Item .env.example .env
```

Ne jamais publier la véritable clé API dans GitHub.

### Initialisation de la base SQL de démonstration

```bash
python -m sql.init_db
```

### Préparation de la base vectorielle

Si la base ChromaDB n'existe pas encore :

```bash
python -m rag.ingest
```

### Lancement de l'application

```bash
streamlit run app.py
```

L'application est ensuite accessible depuis le navigateur à l'adresse locale indiquée par Streamlit.

## 12. Sécurité et limites

- Les clés API doivent être conservées dans le fichier `.env`.
- Le fichier `.env` ne doit pas être publié sur GitHub.
- Les données académiques utilisées pour les démonstrations doivent être considérées comme des données fictives.
- Les résultats de recherche Web doivent être vérifiés.
- La qualité des réponses dépend des documents, des données disponibles et du modèle utilisé.

## 13. Conclusion

UniAssist combine plusieurs technologies d'intelligence artificielle pour proposer un assistant universitaire multi-sources.

Son architecture Agentic RAG permet de sélectionner et de combiner différents outils afin de répondre à des questions variées.
