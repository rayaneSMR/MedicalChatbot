"""
Interface web RHealth — Phases 1 et 2 (RAG PubMed/OpenFDA).

Lancer : streamlit run app.py
"""

import os
import json
import streamlit as st

from healthbot_core import (
    CHATBOT_NAME,
    HF_MODEL,
    create_healthbot,
    enhanced_health_query,
    test_connection,
)
from i18n import LANGUAGES, MODE_CODES, UI
from rag import search_openfda_drug, search_pubmed

st.set_page_config(
    page_title=CHATBOT_NAME,
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

HISTORY_FILE = "chat_history.json"

def load_history_from_json():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {"phase1": [], "phase2": []}
    return {"phase1": [], "phase2": []}

def save_question_to_json(question, phase):
    history = load_history_from_json()
    if phase not in history:
        history[phase] = []
    if question not in history[phase]:
        history[phase].append(question)
        try:
            with open(HISTORY_FILE, "w", encoding="utf-8") as f:
                json.dump(history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            pass

GLOBAL_CSS = """
<style>
    .main-header {
        font-size: 1.85rem;
        font-weight: 700;
        color: var(--primary-color, #0f766e);
        margin-bottom: 0.25rem;
    }
    .sub-header { color: var(--text-color, #64748b); font-size: 0.95rem; margin-bottom: 1rem; opacity: 0.8; }
    .phase-badge {
        display: inline-block;
        background: rgba(20, 184, 166, 0.2);
        color: var(--primary-color, #0f766e);
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-bottom: 0.75rem;
    }
    .disclaimer-bar {
        background: rgba(249, 115, 22, 0.1);
        border: 1px solid rgba(249, 115, 22, 0.3);
        color: #ea580c;
        padding: 0.5rem 1rem;
        border-radius: 8px;
        font-size: 0.85rem;
        margin-bottom: 1rem;
    }
    div[data-testid="stChatMessage"] {
        border-radius: 12px;
        padding: 0.25rem 0;
    }
    [data-testid="stSidebar"] .block-container { padding-top: 1.5rem; }
    .help-box {
        background: var(--secondary-background-color, #f0fdfa);
        border-left: 4px solid var(--primary-color, #14b8a6);
        padding: 0.75rem 1rem;
        border-radius: 0 8px 8px 0;
        font-size: 0.9rem;
        line-height: 1.5;
    }
</style>
"""


def inject_css():
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)


def init_session():
    if "chat_histories" not in st.session_state:
        legacy = st.session_state.get("messages", [])
        st.session_state.chat_histories = {
            "phase1": list(legacy),
            "phase2": [],
        }
    if "awaiting_by_phase" not in st.session_state:
        st.session_state.awaiting_by_phase = {"phase1": None, "phase2": None}

    defaults = {
        "authenticated": False,
        "hf_token": "",
        "healthbot": None,
        "lang": "fr",
        "prev_lang": "fr",
        "app_mode": "phase1",
        "prev_mode": "phase1",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    if st.session_state.get("app_mode") in ("phase3", "phase2_tools"):
        st.session_state.app_mode = "phase1"


def active_phase() -> str:
    return st.session_state.app_mode


def get_messages() -> list:
    return st.session_state.chat_histories[active_phase()]


def set_messages(msgs: list) -> None:
    st.session_state.chat_histories[active_phase()] = msgs


def get_awaiting():
    return st.session_state.awaiting_by_phase.get(active_phase())


def set_awaiting(value):
    st.session_state.awaiting_by_phase[active_phase()] = value


def sync_healthbot_memory():
    """Realigne la memoire Llama (phase 1) avec l'historique affiche."""
    if st.session_state.healthbot and active_phase() == "phase1":
        st.session_state.healthbot.set_language(st.session_state.lang)
        st.session_state.healthbot.load_history(get_messages())


def on_mode_changed(new_mode: str) -> None:
    if new_mode != st.session_state.prev_mode:
        st.session_state.prev_mode = new_mode
        sync_healthbot_memory()


def t(key: str) -> str:
    return UI[st.session_state.lang][key]


def show_help(expanded: bool = False):
    with st.expander(t("help_title"), expanded=expanded):
        st.markdown(t("help_guide"))


def show_help_sidebar():
    with st.expander(t("page_help"), expanded=False):
        st.markdown(t("help_guide"))


def language_selector(location: str = "main") -> None:
    st.markdown(f"**{t('lang_label')}**")
    cols = st.columns(3)
    chosen = st.session_state.lang
    for i, (code, name) in enumerate(LANGUAGES.items()):
        btn_type = "primary" if st.session_state.lang == code else "secondary"
        if cols[i].button(name, key=f"lang_{code}_{location}", use_container_width=True, type=btn_type):
            chosen = code

    if chosen != st.session_state.prev_lang:
        st.session_state.lang = chosen
        st.session_state.prev_lang = chosen
        if st.session_state.healthbot:
            st.session_state.healthbot.set_language(chosen)
        st.rerun()


def mode_selector() -> str:
    st.markdown(f"**{t('mode_label')}**")
    labels = {code: t(f"mode_{code}") for code in MODE_CODES}
    mode = st.radio(
        t("mode_label"),
        options=MODE_CODES,
        format_func=lambda c: labels[c],
        key="mode_radio",
        label_visibility="collapsed",
    )
    on_mode_changed(mode)
    st.session_state.app_mode = mode
    count = len(get_messages())
    st.caption(f"{t('history_label')}: **{count}**")
    return mode


def apply_rtl():
    if st.session_state.lang == "ar":
        st.markdown(
            """
            <style>
            .main .block-container { direction: rtl; text-align: right; }
            [data-testid="stSidebar"] { direction: rtl; text-align: right; }
            </style>
            """,
            unsafe_allow_html=True,
        )


def render_phase_badge():
    badge = t("badge_phase1") if active_phase() == "phase1" else t("badge_phase2")
    st.markdown(f'<span class="phase-badge">{badge}</span>', unsafe_allow_html=True)


def render_disclaimer():
    st.markdown(
        f'<div class="disclaimer-bar">{t("disclaimer_short")}</div>',
        unsafe_allow_html=True,
    )


def sidebar_common():
    st.markdown(f"### {CHATBOT_NAME}")
    st.caption(t("subtitle")[:60] + "...")
    st.divider()
    language_selector("sidebar")
    st.divider()
    mode_selector()
    st.divider()
    st.divider()
    show_help_sidebar()
    st.divider()

    st.markdown("**Historique des questions**")
    history = load_history_from_json()
    phase_hist = history.get(active_phase(), [])
    if phase_hist:
        for i, q in enumerate(reversed(phase_hist)):
            label = q[:30] + ("..." if len(q) > 30 else "")
            if st.sidebar.button(label, key=f"hist_{active_phase()}_{i}"):
                st.session_state["_pending_question"] = q
                st.rerun()
    else:
        st.caption("Aucune question enregistrée")
    st.divider()

    st.success(t("connected"))
    st.caption(f"{t('model')}: `{HF_MODEL}`")

    if st.button(t("new_chat"), use_container_width=True, type="secondary"):
        set_messages([])
        set_awaiting(None)
        if st.session_state.healthbot and active_phase() == "phase1":
            st.session_state.healthbot.reset()
        st.rerun()
    if st.button(t("change_key"), use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.hf_token = ""
        st.session_state.healthbot = None
        st.session_state.chat_histories = {"phase1": [], "phase2": []}
        st.session_state.awaiting_by_phase = {"phase1": None, "phase2": None}
        st.rerun()


def render_sources(ctx: dict) -> None:
    with st.expander(t("sources_title")):
        if not ctx.get("context_parts"):
            st.caption(t("no_sources"))
            return

        drug_info = ctx.get("drug_info")
        if drug_info and drug_info.get("found"):
            st.markdown(f"**{t('openfda_section')} — {drug_info['drug_name']}**")
            st.markdown(f"**Purpose:** {drug_info['purpose']}")
            st.markdown(f"**Warnings:** {drug_info['warnings'][:350]}...")
            if drug_info.get("pediatric_use"):
                st.markdown(f"**Pediatric:** {drug_info['pediatric_use'][:350]}...")

        papers = ctx.get("papers") or []
        valid = [p for p in papers if p.get("title") and p["title"] != "No results found"]
        if valid:
            st.markdown(f"**{t('pubmed_section')}** ({len(valid)} articles)")
            for p in valid:
                title = p["title"]
                if p.get("url"):
                    st.markdown(f"- [{title}]({p['url']})")
                else:
                    st.markdown(f"- {title}")
                if p.get("abstract"):
                    st.caption(p["abstract"][:200] + "...")


def show_login():
    apply_rtl()
    inject_css()

    col_main, col_help = st.columns([2, 1])
    with col_main:
        st.markdown(f'<p class="main-header">{CHATBOT_NAME}</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="sub-header">{t("subtitle")}</p>', unsafe_allow_html=True)
        render_disclaimer()
        language_selector("login")

        with st.container(border=True):
            st.subheader(t("config"))
            st.markdown(t("hf_steps"))
            token = st.text_input(
                t("token_label"),
                type="password",
                placeholder=t("token_placeholder"),
                help=t("token_help"),
            )
            if st.button(t("connect"), type="primary", use_container_width=True):
                with st.spinner(t("checking")):
                    ok, msg = test_connection(token, st.session_state.lang)
                if ok:
                    st.session_state.hf_token = token.strip()
                    st.session_state.healthbot = create_healthbot(
                        st.session_state.hf_token, st.session_state.lang
                    )
                    st.session_state.authenticated = True
                    st.success(msg)
                    st.rerun()
                else:
                    st.error(msg)

    with col_help:
        show_help(expanded=True)


def _chat_loop(ask_fn, caption: str, spinner_msg: str | None = None, show_header: bool = True):
    messages = get_messages()

    if show_header:
        st.markdown(f'<p class="main-header">{CHATBOT_NAME}</p>', unsafe_allow_html=True)
    render_phase_badge()
    st.caption(caption)

    for msg in messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("sources"):
                render_sources(msg["sources"])

    awaiting = get_awaiting()
    if awaiting:
        set_awaiting(None)
        spin = spinner_msg or f"{CHATBOT_NAME} {t('thinking')}"
        with st.chat_message("assistant"):
            with st.spinner(spin):
                answer, extra = ask_fn(awaiting)
            st.markdown(answer)
        entry = {"role": "assistant", "content": answer}
        if isinstance(extra, dict) and not extra.get("blocked"):
            entry["sources"] = extra
        messages.append(entry)
        set_messages(messages)
        st.rerun()

    if not messages:
        st.markdown(f"**{t('examples_title')}**")
        cols = st.columns(len(t("examples")))
        for i, ex in enumerate(t("examples")):
            if cols[i].button(ex, key=f"ex_{i}_{active_phase()}", use_container_width=True):
                st.session_state["_pending_question"] = ex
                st.rerun()

    pending = st.session_state.pop("_pending_question", None)
    prompt = st.chat_input(t("chat_placeholder"))
    user_question = pending or prompt

    if user_question:
        if st.session_state.healthbot:
            st.session_state.healthbot.set_language(st.session_state.lang)
        messages.append({"role": "user", "content": user_question})
        set_messages(messages)
        set_awaiting(user_question)
        save_question_to_json(user_question, active_phase())
        st.rerun()


def show_phase1_chat():
    sync_healthbot_memory()

    def ask(q):
        return st.session_state.healthbot.ask(q), {}

    _chat_loop(ask, t("chat_caption"))


def show_phase2_rag_chat():
    def ask(q):
        return enhanced_health_query(
            st.session_state.hf_token, q, st.session_state.lang
        )

    _chat_loop(ask, t("rag_caption"), t("fetching_rag"), show_header=False)


def show_phase2_api_tools():
    st.caption(t("phase2_tab_tools"))
    tab_pubmed, tab_openfda = st.tabs([t("pubmed_section"), t("openfda_section")])

    with tab_pubmed:
        q = st.text_input(
            t("pubmed_query_label"),
            placeholder="sore throat causes treatment",
            help=t("pubmed_query_help"),
        )
        if st.button(t("pubmed_search_btn"), type="primary", key="btn_pubmed"):
            if q.strip():
                with st.spinner(t("pubmed_search_btn")):
                    papers = search_pubmed(q.strip(), max_results=5)
                for i, p in enumerate(papers, 1):
                    with st.container(border=True):
                        st.markdown(f"**{i}. {p['title']}**")
                        if p.get("url"):
                            st.link_button("PubMed", p["url"])
                        if p.get("abstract"):
                            st.write(p["abstract"])
            else:
                st.warning(t("pubmed_query_label"))

    with tab_openfda:
        drug = st.text_input(t("openfda_drug_label"), placeholder="acetaminophen")
        if st.button(t("openfda_search_btn"), type="primary", key="btn_openfda"):
            if drug.strip():
                with st.spinner(t("openfda_search_btn")):
                    info = search_openfda_drug(drug.strip())
                if info.get("found"):
                    with st.container(border=True):
                        st.success(info["drug_name"])
                        st.markdown(f"**Purpose:** {info['purpose']}")
                        st.markdown(f"**Warnings:** {info['warnings']}")
                        st.markdown(f"**Pediatric:** {info['pediatric_use']}")
                else:
                    st.error(info.get("error", "Not found"))
            else:
                st.warning(t("openfda_drug_label"))


def show_phase2():
    st.markdown(f'<p class="main-header">{CHATBOT_NAME}</p>', unsafe_allow_html=True)
    tab_chat, tab_tools = st.tabs([t("phase2_tab_chat"), t("phase2_tab_tools")])
    with tab_chat:
        show_phase2_rag_chat()
    with tab_tools:
        show_phase2_api_tools()


def show_main():
    apply_rtl()
    inject_css()

    with st.sidebar:
        sidebar_common()

    render_disclaimer()
    mode = st.session_state.app_mode
    if mode == "phase1":
        show_phase1_chat()
    elif mode == "phase2":
        show_phase2()


def main():
    init_session()
    if st.session_state.authenticated and st.session_state.healthbot:
        show_main()
    else:
        show_login()


if __name__ == "__main__":
    main()
