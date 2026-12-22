# Comparaison entre Classic RAG et Agentic RAG — UniAssist

## 1. Introduction

Dans le cadre du projet **UniAssist**, deux architectures de Retrieval-Augmented Generation (RAG) ont été étudiées et développées : le Classic RAG et l'Agentic RAG.

L'objectif est de comparer leurs performances, leurs capacités de recherche et leur flexibilité pour répondre aux questions universitaires.

Le système UniAssist exploite trois sources de données :

- **ChromaDB** : documents universitaires (PDF et TXT).
- **SQLite** : données académiques, notes et moyennes des étudiants.
- **Tavily** : recherche d'informations récentes sur Internet.

## 2. Architecture Classic RAG

Le Classic RAG repose sur un processus de recherche documentaire suivi d'une génération de réponse par un modèle de langage.

### Fonctionnement

1. L'utilisateur pose une question.
2. La question est transformée en représentation vectorielle.
3. ChromaDB recherche les documents les plus similaires.
4. Les quatre documents les plus pertinents sont récupérés (Top 4).
5. Le contexte documentaire est transmis au modèle Ollama.
6. Le modèle génère une réponse à partir des informations récupérées.

### Technologies utilisées

- Python
- LangChain
- ChromaDB
- Ollama
- Nomic Embed Text
- Llama 3.1 8B

### Limites

- Recherche principalement limitée aux documents indexés.
- Pas de sélection dynamique de plusieurs sources.
- Pas d'accès direct aux données SQL ou à Internet dans l'architecture de base.
- Flexibilité limitée pour les questions nécessitant plusieurs types de données.

## 3. Architecture Agentic RAG

L'Agentic RAG améliore le fonctionnement du Classic RAG en intégrant un agent intelligent capable de sélectionner et d'utiliser différents outils selon la question.

### Fonctionnement

1. L'utilisateur pose une question.
2. Les Guardrails vérifient si la question appartient au domaine de UniAssist.
3. L'agent LangGraph analyse la demande.
4. L'agent sélectionne dynamiquement les outils nécessaires :
   - Recherche documentaire avec ChromaDB.
   - Recherche académique avec SQLite.
   - Recherche Web avec Tavily.
5. Les résultats sont combinés lorsque plusieurs sources sont nécessaires.
6. Reflection vérifie et améliore la formulation de la réponse.
7. MemorySaver conserve le contexte conversationnel.
8. La réponse finale est affichée dans Streamlit.

### Technologies utilisées

- Python
- LangChain
- LangGraph
- ChromaDB
- SQLite
- Tavily
- Ollama
- Llama 3.1 8B
- Nomic Embed Text
- Streamlit

### Avantages

- Sélection dynamique des outils.
- Exploitation de plusieurs sources de données.
- Réponse aux questions académiques grâce à SQL.
- Accès aux informations récentes grâce à la recherche Web.
- Gestion du contexte conversationnel.
- Vérification et amélioration des réponses.
- Meilleure flexibilité face aux questions complexes.

## 4. Comparaison des deux architectures

| Critère | Classic RAG | Agentic RAG |
|---|---|---|
| Recherche documentaire | Oui | Oui |
| ChromaDB | Oui | Oui |
| Recherche SQL | Non intégrée | Oui |
| Recherche Web | Non intégrée | Oui |
| Sélection dynamique des outils | Non | Oui |
| Questions multi-sources | Limitée | Oui |
| Mémoire conversationnelle | Non intégrée | MemorySaver |
| Guardrails | Non intégrés | Oui |
| Reflection | Non intégrée | Oui |
| Interface utilisateur | Module de test | Streamlit |
| Complexité | Faible | Élevée |
| Flexibilité | Limitée | Élevée |
| Temps de réponse | Généralement plus court | Dépend du nombre d'outils et d'appels LLM |

## 5. Scénarios de test

Les mêmes scénarios ont été définis pour évaluer les deux architectures.

| N° | Question | Source attendue |
|---|---|---|
| 1 | Quelles sont les étapes pour préparer un PFE ? | ChromaDB |
| 2 | Quelle est la moyenne de l'Étudiant A en Python ? | SQLite |
| 3 | Quelles sont les dernières actualités en intelligence artificielle ? | Tavily |
| 4 | Quelle est la moyenne de l'Étudiant A en Python et quelles compétences Python sont demandées actuellement ? | SQLite + Tavily |
| 5 | Quelles sont les informations sur les stages et les domaines possibles pour un PFE ? | ChromaDB |

## 6. Évaluation des performances

Les deux architectures sont évaluées selon les critères suivants :

- **Temps de réponse :** durée nécessaire pour produire une réponse.
- **Exactitude :** conformité des réponses avec les données de référence.
- **Pertinence :** adéquation entre la question et la réponse.
- **Couverture des sources :** capacité à exploiter les différentes sources disponibles.
- **Flexibilité :** capacité à répondre à des questions simples et complexes.

## 7. Analyse comparative

Le Classic RAG est une architecture adaptée aux questions dont les réponses se trouvent dans un ensemble de documents indexés. Son fonctionnement est simple et généralement moins coûteux en calcul.

L'Agentic RAG propose une approche plus avancée. Grâce à LangGraph, il peut choisir les outils adaptés à la question et combiner les résultats de plusieurs sources.

Cette architecture permet notamment de répondre à des questions nécessitant simultanément des données académiques issues de SQLite et des informations récentes provenant d'Internet.

En contrepartie, l'utilisation de plusieurs outils et de plusieurs appels au modèle de langage peut augmenter le temps de réponse et la complexité du système.

## 8. Conclusion

Cette comparaison montre que les deux architectures répondent à des besoins différents.

Le Classic RAG constitue une solution efficace pour la recherche d'informations dans des documents universitaires.

L'Agentic RAG représente une solution plus flexible et plus complète pour UniAssist, car il permet de combiner la recherche documentaire, l'interrogation d'une base de données SQL et la recherche Web.

Ainsi, l'Agentic RAG a été retenu comme architecture principale du projet UniAssist afin de proposer un assistant universitaire capable de traiter des questions variées et nécessitant plusieurs sources d'informations.

Les conclusions quantitatives définitives seront établies à partir des mesures expérimentales réalisées sur les deux architectures.