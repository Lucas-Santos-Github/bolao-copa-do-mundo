import streamlit as st

from utils.db import load_bolao
from utils.state import calcular_progresso, init_state

st.set_page_config(
    page_title="Bolão Copa 2026",
    page_icon="⚽",
    layout="wide",
)

init_state()

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚽ Bolão Copa 2026")
    st.caption("FIFA World Cup • USA/CAN/MEX 2026")
    st.divider()

    st.markdown("**Seu nome**")
    nome = st.text_input(
        "nome",
        key="participante",
        placeholder="Ex.: Lucas...",
        label_visibility="collapsed",
    )

    # Load saved bolão when name changes
    if nome and nome != st.session_state._bolao_loaded:
        bolao = load_bolao(nome)
        if bolao:
            st.session_state.grupos    = bolao["grupos"]
            st.session_state.terceiros = bolao["terceiros"]
            st.session_state.mata_mata = bolao["mata_mata"]
            st.session_state.telefone  = bolao.get("telefone") or ""
            st.session_state.email     = bolao.get("email") or ""
            st.toast(f"Bolão de **{nome}** carregado ✅")
        st.session_state._bolao_loaded = nome

    st.markdown("**Telefone**")
    st.text_input(
        "telefone",
        key="telefone",
        placeholder="(11) 99999-9999",
        label_visibility="collapsed",
    )

    st.markdown("**E-mail**")
    st.text_input(
        "email",
        key="email",
        placeholder="voce@email.com",
        label_visibility="collapsed",
    )

    if nome:
        pct = calcular_progresso()
        st.progress(pct / 100)
        st.caption(f"Progresso: {pct}%")
    else:
        st.info("👆 Digite seu nome para começar")

    st.divider()
    st.caption("🏆 Final: 19 jul · MetLife Stadium, NJ")

# ── Navigation ────────────────────────────────────────────────────────────────
pages = [
    st.Page("app_pages/grupos.py",    title="Fase de Grupos",   icon="🏟️"),
    st.Page("app_pages/terceiros.py", title="Terceiros Lugares", icon="🥉"),
    st.Page("app_pages/mata_mata.py", title="Mata-Mata",         icon="⚔️"),
    st.Page("app_pages/meu_bolao.py", title="Meu Bolão",         icon="📋"),
]

page = st.navigation(pages, position="top")
page.run()
