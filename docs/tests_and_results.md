
# UniAssist – Tests et résultats

## 1. Introduction

Cette section présente les tests réalisés sur UniAssist afin d'évaluer le fonctionnement de son architecture Agentic RAG.

Les tests ont pour objectif de vérifier :

- La recherche documentaire.
- La recherche dans la base SQL.
- La recherche Web.
- La combinaison de plusieurs sources.
- La mémoire conversationnelle.
- Les mécanismes de contrôle et d'amélioration.
- Le comportement de l'interface utilisateur.

## 2. Environnement de test

| Élément | Configuration |
|---|---|
| Langage | Python |
| Interface | Streamlit |
| Orchestration | LangGraph |
| Modèle LLM | Llama 3.1 8B |
| Embeddings | Nomic Embed Text |
| Base vectorielle | ChromaDB |
| Base relationnelle | SQLite |
| Recherche Web | Tavily |
| Exécution du LLM | Ollama |

## 3. Tests fonctionnels

### Test 1 : Recherche documentaire

**Question :**

Quelles sont les conditions pour effectuer un stage ?

**Source utilisée :**

Documents universitaires stockés dans ChromaDB.

**Résultat observé :**

Le système récupère les informations relatives aux stages et au projet de fin d'études présentes dans les documents.

Il peut présenter les différentes étapes de préparation d'un PFE.

**Statut :** Réussi.

### Test 2 : Étapes de préparation du PFE

**Question :**

Quelles sont les étapes pour préparer un PFE ?

**Source utilisée :**

Documents universitaires.

**Résultat observé :**

L'agent récupère les informations relatives à la préparation du projet de fin d'études et génère une réponse structurée.

**Statut :** Réussi.

### Test 3 : Recherche SQL

**Question :**

Quelle est la moyenne de l'Étudiant A en Python ?

**Source utilisée :**

Base de données SQLite.

**Résultat observé :**

La moyenne de l'Étudiant A en Python est de 13,2/20 (données de démonstration).

**Statut :** Réussi.

### Test 4 : Recherche SQL – autre étudiant

**Question :**

Quelle est la moyenne de l'Étudiant B en Python ?

**Source utilisée :**

Base de données SQLite.

**Résultat observé :**

La moyenne de l'Étudiant B en Python est de 12,2/20 (données de démonstration).

**Statut :** Réussi.

### Test 5 : Gestion des données manquantes

**Question :**

Quelle est la note de l'Étudiant A en Java ?

**Source utilisée :**

Base de données SQLite.

**Résultat observé :**

Le système indique qu'il n'existe pas de note pour l'Étudiant A en Java dans les données de démonstration disponibles.

**Statut :** Réussi.

### Test 6 : Comparaison de deux étudiants

**Question :**

Compare la moyenne de l'Étudiant A et de l'Étudiant B en Python.

**Source utilisée :**

Base de données SQLite.

**Résultat observé :**

- Étudiant A : 13,2/20.
- Étudiant B : 12,2/20.
- Différence : 1 point.

Le système identifie l'Étudiant A comme ayant le meilleur résultat.

**Statut :** Réussi.

### Test 7 : Recherche Web

**Question :**

Quelles sont les dernières actualités en intelligence artificielle ?

**Source utilisée :**

Tavily.

**Résultat observé :**

L'agent effectue une recherche Web et exploite les informations récupérées pour produire une réponse.

**Statut :** Réussi.

### Test 8 : Combinaison SQL et Web

**Question :**

Quelle est la moyenne de l'Étudiant A en Python et quelles sont les compétences Python demandées actuellement sur le marché ?

**Sources utilisées :**

- SQLite pour la moyenne académique.
- Tavily pour les compétences demandées sur le marché.

**Résultat observé :**

L'agent combine les résultats des deux sources pour répondre aux différentes parties de la question.

**Statut :** Réussi.

## 4. Synthèse des tests fonctionnels

| Test | Fonctionnalité | Résultat |
|---|---|---|
| 1 | Recherche documentaire | Réussi |
| 2 | Préparation du PFE | Réussi |
| 3 | Recherche SQL | Réussi |
| 4 | Recherche SQL | Réussi |
| 5 | Données manquantes | Réussi |
| 6 | Comparaison SQL | Réussi |
| 7 | Recherche Web | Réussi |
| 8 | Combinaison SQL + Web | Réussi |

## 5. Évaluation de l'architecture Agentic RAG

L'architecture Agentic RAG présente plusieurs avantages :

- Sélection dynamique des outils.
- Possibilité de combiner plusieurs sources.
- Gestion du contexte conversationnel.
- Accès aux informations structurées et non structurées.
- Possibilité de rechercher des informations récentes.

Cependant, elle présente également certaines limites :

- Le temps de réponse peut augmenter lorsque plusieurs outils sont sollicités.
- La qualité des résultats dépend des sources disponibles.
- La recherche Web nécessite une connexion Internet et une clé API.
- Les réponses générées par le modèle peuvent contenir des erreurs.

## 6. Comparaison Classic RAG et Agentic RAG

| Critère | Classic RAG | Agentic RAG |
|---|---|---|
| Recherche documentaire | Oui | Oui |
| Recherche SQL | Non intégrée | Oui |
| Recherche Web | Non intégrée | Oui |
| Sélection dynamique des outils | Non | Oui |
| Combinaison de sources | Limitée | Oui |
| Mémoire conversationnelle | Non intégrée dans la version de base | Oui |
| Reflection | Non intégrée dans la version de base | Oui |
| Complexité | Faible | Plus élevée |

## 7. Mesure des performances

Les performances doivent être mesurées dans les mêmes conditions pour les deux architectures.

Les indicateurs retenus sont :

- Temps moyen de réponse.
- Pertinence des réponses.
- Exactitude des informations.
- Capacité à traiter les questions multi-sources.

**Méthode de mesure :**

1. Utiliser les mêmes questions pour les deux systèmes.
2. Réaliser plusieurs exécutions par question.
3. Mesurer le temps de réponse.
4. Comparer les réponses avec les informations de référence.
5. Calculer les moyennes des résultats.

Les pourcentages doivent être calculés à partir d'une grille d'évaluation définie et de réponses vérifiées.

## 8. Optimisation des performances

Plusieurs optimisations ont été envisagées ou appliquées :

- Utilisation d'un modèle LLM exécuté localement avec Ollama.
- Limitation du nombre de documents récupérés à Top 4.
- Réduction du nombre maximal de tokens générés.
- Limitation du nombre d'itérations de l'agent.
- Regroupement de la vérification et de l'amélioration des réponses dans une seule étape de Reflection.

Ces optimisations visent à réduire le temps de réponse tout en conservant la qualité des résultats.

## 9. Conclusion

Les tests fonctionnels montrent que UniAssist peut répondre à des questions universitaires en exploitant différentes sources de données.

L'architecture Agentic RAG permet de dépasser les limites d'une recherche documentaire classique grâce à la sélection dynamique des outils et à la combinaison des sources.

Les mesures quantitatives permettront de compléter cette évaluation et de comparer objectivement les performances du Classic RAG et de l'Agentic RAG.
