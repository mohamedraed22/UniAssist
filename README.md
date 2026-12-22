
# 🎓 UniAssist – Assistant Universitaire Intelligent

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Streamlit](https://img.shields.io/badge/Interface-Streamlit-red)
![LangChain](https://img.shields.io/badge/Framework-LangChain-green)
![LangGraph](https://img.shields.io/badge/Agent-LangGraph-purple)
![Ollama](https://img.shields.io/badge/LLM-Ollama-black)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📌 Présentation

**UniAssist** est un assistant universitaire intelligent basé sur une architecture **Agentic RAG (Retrieval-Augmented Generation)**.

Il permet aux étudiants d'obtenir des réponses à leurs questions universitaires en exploitant plusieurs sources d'information :

- 📚 Documents universitaires.
- 📊 Base de données académique.
- 🌐 Informations récentes disponibles sur le Web.

Contrairement à un RAG classique, UniAssist utilise un agent intelligent capable de sélectionner dynamiquement les outils nécessaires pour répondre aux questions des utilisateurs.

## 🎯 Objectifs du projet

- Faciliter l'accès aux informations universitaires.
- Fournir des réponses basées sur plusieurs sources.
- Automatiser la recherche d'informations.
- Exploiter les données académiques structurées et non structurées.
- Améliorer la qualité des réponses grâce à Reflection et aux Guardrails.
- Conserver le contexte des conversations.

## ✨ Fonctionnalités principales

### 1. Recherche documentaire
- Chargement des documents universitaires.
- Découpage en fragments.
- Génération d'embeddings.
- Recherche sémantique avec ChromaDB.

### 2. Recherche académique SQL
- Consultation des informations des étudiants.
- Recherche des notes par module.
- Calcul des moyennes.
- Comparaison des résultats académiques.

### 3. Recherche Web
- Recherche d'informations récentes.
- Exploitation de sources externes avec Tavily.
- Réponses concernant les actualités et les technologies.

### 4. Agentic RAG
- Sélection dynamique des outils.
- Combinaison de plusieurs sources.
- Gestion des questions complexes.
- Orchestration avec LangGraph.

### 5. Mémoire conversationnelle
- Conservation du contexte.
- Gestion de plusieurs conversations.
- Utilisation de MemorySaver.

### 6. Reflection et Guardrails
- Contrôle des questions et des réponses.
- Réexamen des réponses générées.
- Amélioration de la cohérence des réponses.

### 7. Interface utilisateur
- Interface développée avec Streamlit.
- Thème sombre personnalisé.
- Historique des conversations.
- Création de nouvelles conversations.
- Affichage des réponses finales.

## 🏗️ Architecture du système

```mermaid
flowchart TD
    A[Utilisateur] --> B[Streamlit]
    B --> C[Agentic RAG - LangGraph]

    C --> D{Sélection dynamique des outils}

    D --> E[Recherche documentaire]
    D --> F[Recherche SQL]
    D --> G[Recherche Web]

    E --> H[ChromaDB]
    F --> I[SQLite]
    G --> J[Tavily]

    H --> K[Résultats]
    I --> K
    J --> K

    K --> L[Reflection et Guardrails]
    L --> M[Réponse finale]

    C <--> N[MemorySaver]
    M --> B
```

## 🛠️ Technologies utilisées

| Technologie | Rôle |
|---|---|
| Python | Langage principal |
| Streamlit | Interface utilisateur |
| LangChain | Intégration des composants IA |
| LangGraph | Orchestration de l'agent |
| Ollama | Exécution locale du LLM |
| Llama 3.1 8B | Génération des réponses |
| ChromaDB | Base vectorielle |
| Nomic Embed Text | Génération des embeddings |
| SQLite | Stockage des données académiques |
| Tavily | Recherche Web |

## 📂 Structure du projet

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
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

La base SQLite et l'index ChromaDB sont créés localement pendant l'installation ; ils ne sont pas inclus dans le dépôt.

## ⚙️ Installation et configuration

### 1. Prérequis

Avant de commencer, installer :

- Python 3.11 ou version compatible avec les dépendances.
- Ollama.
- Git.
- Une clé API Tavily.

### 2. Cloner le projet

```bash
git clone https://github.com/mohamedraed22/UniAssist.git
cd UniAssist
```

### 3. Créer un environnement virtuel

```bash
python -m venv .venv
```

Activer l'environnement sous Windows PowerShell :

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 5. Télécharger les modèles Ollama

```bash
ollama pull llama3.1:8b
ollama pull nomic-embed-text:latest
```

### 6. Configurer les variables d'environnement

Copier le modèle de configuration à la racine, puis renseigner sa propre clé Tavily :

```powershell
Copy-Item .env.example .env
```

La clé Tavily est nécessaire pour les questions de recherche Web. Ne jamais publier le fichier `.env` ni sa véritable clé API.

### 7. Préparer les données SQL de démonstration

Créer la base SQLite locale avec des étudiants de démonstration anonymisés :

```bash
python -m sql.init_db
```

### 8. Préparer la base vectorielle

Si la base ChromaDB n'existe pas encore :

```bash
python -m rag.ingest
```

### 9. Lancer l'application

```bash
streamlit run app.py
```

L'application sera accessible à l'adresse locale affichée dans le terminal, généralement :

http://localhost:8501

## 🧪 Tests et évaluation

Plusieurs scénarios fonctionnels ont été testés :

| Scénario | Résultat |
|---|---|
| Recherche dans les documents | Réussi |
| Recherche des notes d'un étudiant | Réussi |
| Calcul des moyennes | Réussi |
| Comparaison des étudiants | Réussi |
| Recherche Web | Réussi |
| Combinaison SQL et Web | Réussi |
| Gestion des données manquantes | Réussi |

Les performances quantitatives et la comparaison avec le Classic RAG sont présentées dans :

`docs/tests_and_results.md`

## 📖 Documentation

La documentation technique est disponible dans le dossier `docs/` :

- [Architecture du système](docs/architecture.md)
- [Documentation technique](docs/technical_documentation.md)
- [Tests et résultats](docs/tests_and_results.md)

## 🔐 Sécurité

- Les clés API sont stockées dans `.env`.
- Les données sensibles ne doivent pas être publiées sur GitHub.
- Les données académiques de démonstration sont fictives.
- Les informations externes doivent être vérifiées avant utilisation.

## 🚀 Perspectives d'amélioration

Plusieurs améliorations peuvent être envisagées :

- Ajouter de nouvelles sources de données.
- Améliorer la précision de la recherche documentaire.
- Ajouter une authentification des utilisateurs.
- Ajouter des outils universitaires supplémentaires.
- Améliorer les performances de l'agent.
- Déployer l'application sur un serveur distant.

## 👨‍💻 Auteur

Projet réalisé dans le cadre d'un travail académique en Data Science et Intelligence Artificielle.

**UniAssist – Assistant Universitaire Intelligent**
