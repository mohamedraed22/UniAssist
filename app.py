
import streamlit as st
import uuid
import time

from agent.agentic_rag import ask_agent


# ============================================================
# 1. CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="UniAssist",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. STYLE CSS - DARK PURPLE THEME
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #121212;
    color: #FFFFFF;
}

header {
    background: transparent !important;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #000000;
    border-right: 1px solid #282828;
}

[data-testid="stSidebar"] h2 {
    color: #A970FF;
}

/* TITRES */

h1, h2, h3 {
    color: #FFFFFF;
}

p {
    color: #B3B3B3;
}

.brand {
    color: #A970FF;
    font-weight: 800;
}

.subtitle {
    color: #B3B3B3;
    font-size: 15px;
}

/* ACCUEIL */

.welcome-title {
    font-size: 38px;
    font-weight: 800;
    color: white;
    margin-bottom: 5px;
}

.welcome-subtitle {
    color: #A970FF;
    font-size: 25px;
    font-weight: 700;
}

/* MESSAGES */

[data-testid="stChatMessage"] {
    background-color: #242424;
    border: 1px solid #333333;
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 15px;
}

/* ZONE DE SAISIE */

[data-testid="stChatInput"] {
    background-color: #242424;
    border: 1px solid #444444;
    border-radius: 30px;
}

[data-testid="stChatInput"] textarea {
    color: white !important;
}

/* BOUTONS */

.stButton > button {
    background-color: #242424;
    color: white;
    border: 1px solid #383838;
    border-radius: 12px;
    min-height: 48px;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #333333;
    border-color: #A970FF;
    color: #A970FF;
}

div[data-testid="stButton"] button[kind="primary"] {
    background-color: #A970FF;
    color: #000000;
    border: none;
    font-weight: 700;
}

div[data-testid="stButton"] button[kind="primary"]:hover {
    background-color: #BD96FF;
    color: #000000;
}

/* SEPARATEURS */

hr {
    border-color: #282828;
}

/* TEMPS DE REPONSE */

.response-time {
    color: #A970FF;
    font-size: 12px;
    margin-top: 10px;
}

/* CHARGEMENT */

.stSpinner > div {
    border-top-color: #A970FF !important;
}

/* FOCUS */

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #A970FF !important;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. INITIALISATION
# ============================================================

if "conversations" not in st.session_state:

    first_id = str(uuid.uuid4())

    st.session_state.conversations = {
        first_id: {
            "title": "Nouvelle conversation",
            "thread_id": first_id,
            "messages": []
        }
    }

    st.session_state.active_conversation_id = first_id


if "active_conversation_id" not in st.session_state:

    first_id = str(uuid.uuid4())

    st.session_state.conversations[first_id] = {
        "title": "Nouvelle conversation",
        "thread_id": first_id,
        "messages": []
    }

    st.session_state.active_conversation_id = first_id


active_id = st.session_state.active_conversation_id

if active_id not in st.session_state.conversations:

    active_id = str(uuid.uuid4())

    st.session_state.conversations[active_id] = {
        "title": "Nouvelle conversation",
        "thread_id": active_id,
        "messages": []
    }

    st.session_state.active_conversation_id = active_id


conversation = st.session_state.conversations[active_id]
messages = conversation["messages"]


# ============================================================
# 4. SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## 🎓 UniAssist")

    st.caption("YOUR INTELLIGENT UNIVERSITY ASSISTANT")

    st.markdown("---")

    # Nouvelle conversation

    if st.button(
        "＋  Nouvelle conversation",
        type="primary",
        use_container_width=True
    ):

        new_id = str(uuid.uuid4())

        st.session_state.conversations[new_id] = {
            "title": "Nouvelle conversation",
            "thread_id": new_id,
            "messages": []
        }

        st.session_state.active_conversation_id = new_id

        st.rerun()

    st.markdown("### 📚 Votre historique")

    # Historique des conversations

    for conv_id, conv in reversed(
        list(st.session_state.conversations.items())
    ):

        title = conv["title"]

        if len(title) > 25:
            title = title[:25] + "..."

        is_active = conv_id == active_id

        prefix = "🟣 " if is_active else "💬 "

        if st.button(
            prefix + title,
            key=f"conversation_{conv_id}",
            use_container_width=True
        ):

            st.session_state.active_conversation_id = conv_id

            st.rerun()

    st.markdown("---")

    st.markdown("### À propos")

    st.caption(
        "UniAssist utilise l'architecture Agentic RAG "
        "pour répondre à vos questions universitaires."
    )

    st.markdown("---")

    st.markdown("🟣 Documents")
    st.markdown("🟣 Base de données SQL")
    st.markdown("🟣 Recherche Web")

    st.markdown("---")

    st.caption("UniAssist © 2026")


# ============================================================
# 5. EN-TETE PRINCIPAL
# ============================================================

st.markdown(
    '<h1 style="text-align:center;">🎓 UniAssist</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle" style="text-align:center;">'
    'Votre espace universitaire intelligent'
    '</p>',
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# 6. MESSAGE D'ACCUEIL
# ============================================================

if not messages:

    st.markdown(
        '<div class="welcome-title">Bonjour ! 👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome-subtitle">'
        'Que souhaitez-vous apprendre aujourd’hui ?'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Je suis UniAssist, votre assistant universitaire intelligent."
    )

    st.markdown("### Explorez les possibilités")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.markdown("### 📚 Documents universitaires")

            st.caption(
                "Cours, stages, PFE et règlements universitaires."
            )

            if st.button(
                "Découvrir les stages et PFE",
                key="suggest_docs",
                use_container_width=True
            ):

                st.session_state.pending_question = (
                    "Quelles sont les étapes pour préparer un PFE ?"
                )

                st.rerun()

        with st.container(border=True):

            st.markdown("### 🏫 Modules et résultats")

            st.caption(
                "Informations sur les modules et les notes."
            )

            if st.button(
                "Consulter les modules",
                key="suggest_modules",
                use_container_width=True
            ):

                st.session_state.pending_question = (
                    "Quels sont les modules disponibles dans la base de données ?"
                )

                st.rerun()

    with col2:

        with st.container(border=True):

            st.markdown("### 📊 Étudiants et notes")

            st.caption(
                "Moyennes, résultats et comparaison des étudiants."
            )

            if st.button(
                "Tester une moyenne",
                key="suggest_grades",
                use_container_width=True
            ):

                st.session_state.pending_question = (
                    "Quelle est la moyenne de l'Étudiant A en Python ?"
                )

                st.rerun()

        with st.container(border=True):

            st.markdown("### 🌐 Actualités et Web")

            st.caption(
                "Informations récentes et recherche sur Internet."
            )

            if st.button(
                "Explorer les actualités IA",
                key="suggest_web",
                use_container_width=True
            ):

                st.session_state.pending_question = (
                    "Quelles sont les dernières actualités en intelligence artificielle ?"
                )

                st.rerun()

    st.markdown("---")

    st.caption("🟣 Documents  ·  SQL  ·  Recherche Web")


# ============================================================
# 7. AFFICHAGE DE L'HISTORIQUE
# ============================================================

for message in messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("response_time") is not None:

            st.markdown(
                f"""
                <div class="response-time">
                    ⏱️ Temps de réponse :
                    {message["response_time"]:.2f} secondes
                </div>
                """,
                unsafe_allow_html=True
            )


# ============================================================
# 8. ZONE DE SAISIE
# ============================================================

question = st.chat_input(
    "Posez votre question à UniAssist..."
)

# Récupérer une question issue d'une suggestion

if "pending_question" in st.session_state:

    question = st.session_state.pop("pending_question")


# ============================================================
# 9. TRAITEMENT AGENTIC RAG
# ============================================================

if question:

    messages.append({
        "role": "user",
        "content": question
    })

    # Définir le titre de la conversation

    if conversation["title"] == "Nouvelle conversation":

        conversation["title"] = question[:35]

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "UniAssist réfléchit et prépare votre réponse..."
            ):

                start_time = time.perf_counter()

                result = ask_agent(
                    question,
                    thread_id=conversation["thread_id"]
                )

                elapsed_time = time.perf_counter() - start_time

            if result and result.get("success"):

                answer = result.get(
                    "answer",
                    "Aucune réponse n'a été générée."
                )

                # Afficher uniquement la réponse finale

                st.markdown(answer)

                st.markdown(
                    f"""
                    <div class="response-time">
                        ⏱️ Temps de réponse :
                        {elapsed_time:.2f} secondes
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                messages.append({
                    "role": "assistant",
                    "content": answer,
                    "response_time": elapsed_time
                })

            else:

                error_message = (
                    result.get(
                        "error",
                        "Une erreur est survenue."
                    )
                    if result
                    else "L'assistant n'a retourné aucun résultat."
                )

                st.error(error_message)

                messages.append({
                    "role": "assistant",
                    "content": error_message
                })

        except Exception:

            error_message = (
                "Une erreur est survenue pendant le traitement "
                "de votre question. Vérifiez le terminal."
            )

            st.error(error_message)

            messages.append({
                "role": "assistant",
                "content": error_message
            })

    st.session_state.conversations[active_id] = conversation

    st.rerun()
