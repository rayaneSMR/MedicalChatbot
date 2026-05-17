# RHealth — Assistant Medical Intelligent (Phases 1 & 2)

**RHealth** est une application web interactive basée sur Streamlit servant d'assistant virtuel de santé générale à but éducatif. Elle combine l'intelligence du modèle de langage **Llama-3.1-8B-Instruct** (via HuggingFace) avec une architecture RAG (Retrieval-Augmented Generation) connectée en temps réel à **PubMed** et **OpenFDA**.

---

##  Fonctionnalités Principales

###  Phase 1 : Chatbot Médical Intelligent (Mémoire active)
*   **Modèle de base** : `meta-llama/Llama-3.1-8B-Instruct:cerebras` (exécuté via HuggingFace).
*   **Filtres de Sécurité** : Analyse les questions de l'utilisateur pour détecter des mots-clés d'urgence vitale (ex. arrêt cardiaque) ou de comportement dangereux (ex. automédication risquée) afin de bloquer le prompt et rediriger vers les urgences réelles.
*   **Mémoire Conversationnelle** : Le chatbot se souvient du contexte de la discussion au cours d'une session.
*   **Trilingue** : Interface et réponses entièrement supportées en **Français**, **Anglais** et **Arabe** (avec gestion automatique de l'orientation RTL - Right-to-Left).

###  Phase 2 : RAG Médical Avancé (PubMed & OpenFDA)
*   **Recherche PubMed** : Récupère les résumés et les titres d'articles scientifiques récents sur l'API PubMed pour enrichir le contexte fourni au modèle.
*   **Recherche OpenFDA** : Recherche des informations officielles sur les médicaments (usages, avertissements, utilisation pédiatrique) sur l'API officielle de la FDA américaine.
*   **Génération Enrichie (RAG)** : Synthetise les réponses à partir des documents trouvés tout en affichant clairement les sources (liens PubMed et données FDA) sous forme d'accordéon cliquable.
*   **Onglet Outils API** : Permet à l'utilisateur de chercher directement dans PubMed et OpenFDA sans passer par le chatbot.

###  Historique & Persistance
*   **Historique Local JSON** : Les questions posées par l'utilisateur sont sauvegardées localement dans `chat_history.json`.
*   **Re-questionnement Facile** : La barre latérale (Sidebar) affiche un historique des questions passées. Cliquez sur une question pour interroger à nouveau le modèle instantanément.

###  Design Premium & Adaptatif
*   Entièrement compatible avec les thèmes **Clair** et **Sombre** de Streamlit.
*   Les couleurs s'adaptent de manière fluide sans compromettre la lisibilité du texte grâce à l'intégration de variables CSS dynamiques.

---

##  Architecture du Code (`task4/`)

*   `app.py` : Le point d'entrée principal de l'application web Streamlit (gestion de l'UI, de l'état de la session et de la boucle de chat).
*   `healthbot_core.py` : Logique centrale (initialisation du client API HuggingFace, gestion de la classe `HealthChatbot`, vérifications de sécurité, requêtes LLM).
*   `rag.py` : Intégration de la recherche d'articles PubMed et d'informations OpenFDA, construction du prompt enrichi.
*   `i18n.py` : Gestion des traductions de l'interface en français, anglais et arabe, ainsi que les invites système (System Prompts).
*   `chat_history.json` : Fichier généré automatiquement qui stocke l'historique des questions de l'utilisateur.

---

##  Comment Démarrer l'Application

### 1. Prérequis
Assurez-vous d'avoir Python 3.8+ installé. Installez ensuite les dépendances requises :
```bash
pip install streamlit requests
```

### 2. Clé d'API HuggingFace
L'application requiert un jeton d'accès HuggingFace valide (commençant par `hf_...`) pour pouvoir interroger le modèle Llama 3.1. Vous pouvez le générer gratuitement sur votre profil HuggingFace.

### 3. Lancer l'interface Streamlit
Ouvrez votre terminal dans le dossier `task4` et exécutez la commande suivante :
```bash
streamlit run app.py
```
Une page web s'ouvrira automatiquement dans votre navigateur (généralement à l'adresse `http://localhost:8501`).

---

##  Guide d'Utilisation de l'Interface

1.  **Configuration Initiale (Connexion)** :
    *   Sélectionnez votre langue sur la page de connexion (Français, English, العربية).
    *   Collez votre jeton HuggingFace (`hf_...`) dans le champ prévu et cliquez sur **Se connecter / Connect**.
2.  **Choix du Mode** :
    *   Dans la barre latérale, vous pouvez naviguer entre le **Mode Phase 1** (Chatbot standard) et le **Mode Phase 2** (Chatbot avec RAG PubMed/OpenFDA + Outils d'API).
3.  **Chatter avec l'Assistant** :
    *   Saisissez votre question dans le champ en bas de la page ou cliquez sur l'un des exemples de questions proposés au démarrage.
    *   **En Phase 2**, l'assistant affichera un bouton déroulant **"Sources utilisées"** répertoriant les articles PubMed et les données OpenFDA récupérés pour formuler sa réponse.
4.  **Historique de Navigation** :
    *   Toutes les questions que vous posez s'enregistrent dans la section **"Historique des questions"** de la barre latérale.
    *   Cliquez sur n'importe quel bouton de l'historique pour reposer instantanément cette question à l'assistant.
5.  **Nouvelle Discussion / Déconnexion** :
    *   Cliquez sur **"Nouvelle discussion"** pour effacer l'historique de la discussion en cours dans l'interface.
    *   Cliquez sur **"Changer de clé API"** pour vous déconnecter et saisir un autre jeton HuggingFace.

---

>  **Avertissement Légal** : Cette application est fournie exclusivement à but éducatif et d'apprentissage scientifique. Elle ne remplace en aucun cas un avis médical professionnel, un diagnostic ou un traitement.
