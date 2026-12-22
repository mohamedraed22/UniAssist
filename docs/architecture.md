
# UniAssist – Architecture du système

## 1. Présentation du projet

UniAssist est un assistant universitaire intelligent basé sur une architecture Agentic RAG (Retrieval-Augmented Generation).

Son objectif est de permettre aux étudiants d'obtenir des réponses à leurs questions universitaires en utilisant plusieurs sources d'information :

- Documents universitaires.
- Base de données relationnelle.
- Informations disponibles sur le Web.

Contrairement à un RAG classique, UniAssist utilise un agent intelligent capable de sélectionner dynamiquement les outils nécessaires pour répondre à une question.

## 2. Architecture générale

L'architecture du système est composée de plusieurs couches :

1. Interface utilisateur.
2. Agent intelligent.
3. Outils de récupération des informations.
4. Mécanismes de vérification et d'amélioration.
5. Génération de la réponse finale.

## 3. Schéma architectural

```mermaid
flowchart TD
    A[Utilisateur] --> B[Interface Streamlit]
    B --> C[Agent Agentic RAG - LangGraph]

    C --> D{Sélection des outils}

    D --> E[Document Retriever]
    D --> F[SQL Retriever]
    D --> G[Web Search]

    E --> H[ChromaDB]
    F --> I[SQLite]
    G --> J[Tavily]

    E --> K[Résultats]
    F --> K
    G --> K

    K --> L[Reflection]
    L --> M[Guardrails]
    M --> N[Réponse finale]

    C <--> O[MemorySaver]
    N --> B
```

## 4. Description des composants

### 4.1 Interface utilisateur – Streamlit

L'interface Streamlit permet à l'utilisateur de communiquer avec UniAssist.

Fonctionnalités principales :

- Saisie des questions.
- Affichage des réponses.
- Gestion de plusieurs conversations.
- Historique des échanges.
- Affichage des messages d'erreur et de chargement.

### 4.2 Agent intelligent – LangGraph

L'agent constitue le cœur du système.

Il analyse la question de l'utilisateur et décide quels outils utiliser.

Il peut :

- Interroger les documents universitaires.
- Rechercher des informations dans la base SQL.
- Effectuer une recherche sur Internet.
- Combiner plusieurs outils pour répondre à une question complexe.

### 4.3 Recherche documentaire – ChromaDB

Le système utilise ChromaDB pour stocker les représentations vectorielles des documents.

Le processus comprend :

1. Chargement des documents.
2. Découpage en fragments (chunks).
3. Transformation des fragments en embeddings.
4. Stockage dans ChromaDB.
5. Recherche des fragments les plus pertinents.

Le modèle d'embedding utilisé est `nomic-embed-text`.

### 4.4 Recherche SQL – SQLite

SQLite permet d'accéder aux informations structurées.

La base de données contient notamment les tables :

- `etudiants`
- `modules`
- `notes`

Le système peut répondre à des questions concernant :

- Les notes des étudiants.
- Les moyennes par module.
- La comparaison des résultats.
- Les résultats académiques.

La moyenne est calculée avec la formule :

Moyenne = 0.4 × Note CC + 0.6 × Note Examen.

### 4.5 Recherche Web – Tavily

Tavily permet de récupérer des informations récentes disponibles sur Internet.

Cet outil est utilisé pour les questions nécessitant des informations externes ou actualisées.

### 4.6 Mémoire conversationnelle

LangGraph MemorySaver permet de conserver le contexte des conversations.

Chaque conversation possède un identifiant (`thread_id`) permettant de retrouver son propre contexte.

### 4.7 Guardrails et Reflection

Les Guardrails permettent de contrôler les questions et les réponses.

Reflection permet de réexaminer et d'améliorer la réponse générée par le modèle.

Ces mécanismes contribuent à améliorer la qualité et la fiabilité des réponses.

## 5. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| Streamlit | Interface utilisateur |
| LangChain | Intégration des modèles et outils |
| LangGraph | Orchestration de l'agent |
| Ollama | Exécution locale du modèle LLM |
| Llama 3.1 | Génération des réponses |
| ChromaDB | Stockage vectoriel |
| SQLite | Base de données relationnelle |
| Tavily | Recherche Web |
| Nomic Embed Text | Génération des embeddings |

## 6. Fonctionnement global

Lorsqu'un utilisateur pose une question :

1. Streamlit reçoit la question.
2. L'agent analyse son contenu.
3. L'agent sélectionne le ou les outils nécessaires.
4. Les outils récupèrent les informations pertinentes.
5. L'agent exploite les résultats obtenus.
6. Reflection et les mécanismes de contrôle interviennent.
7. Le modèle génère la réponse finale.
8. La réponse est affichée dans l'interface.

## 7. Conclusion

L'architecture UniAssist permet de combiner plusieurs sources d'information dans un seul assistant intelligent.

L'utilisation de LangGraph rend possible une sélection dynamique des outils et une meilleure gestion des questions complexes.
