import streamlit as st

from data.bracket import assign_terceiros
from data.times import GRUPOS, TIMES_POR_GRUPO
from utils.db import list_boloes, save_bolao
from utils.state import calcular_progresso, display_time, grupos_completos

st.header("📋 Meu Bolão")

if not st.session_state.get("participante"):
    st.warning("👈 Digite seu nome na barra lateral para começar.")
    st.stop()

nome = st.session_state.participante
tab_meu, tab_todos = st.tabs(["📝 Meu Palpite", "👥 Participantes"])

# ── Tab: Meu Palpite ──────────────────────────────────────────────────────────
with tab_meu:
    pct = calcular_progresso()
    col_info, col_btn = st.columns([3, 1])

    with col_info:
        st.markdown(f"**Participante:** {nome}")
        contato = " · ".join(
            x for x in (
                st.session_state.get("telefone", ""),
                st.session_state.get("email", ""),
            ) if x
        )
        if contato:
            st.caption(f"📇 {contato}")
        st.progress(pct / 100, text=f"Preenchimento: {pct}%")

    with col_btn:
        st.markdown("")  # spacer
        if st.button("💾 Salvar Bolão", type="primary", use_container_width=True):
            telefone = (st.session_state.get("telefone") or "").strip()
            email = (st.session_state.get("email") or "").strip()
            if not telefone or not email:
                st.error("📱 Preencha **telefone** e **e-mail** na barra lateral antes de salvar.")
            elif "@" not in email or "." not in email.split("@")[-1]:
                st.error("✉️ E-mail inválido. Confira o endereço na barra lateral.")
            else:
                with st.spinner("Salvando..."):
                    ok = save_bolao(
                        nome,
                        st.session_state.grupos,
                        st.session_state.terceiros,
                        st.session_state.mata_mata,
                        telefone=telefone,
                        email=email,
                    )
                if ok:
                    st.success("Bolão salvo com sucesso! ✅")
                else:
                    st.error("Erro ao salvar. Verifique a conexão com o banco.")

    st.divider()

    # ── Grupos summary ─────────────────────────────────────────────────────────
    g_completos = grupos_completos()
    st.markdown(f"### 🏟️ Fase de Grupos  —  {g_completos}/12 grupos preenchidos")

    if g_completos > 0:
        rows = [GRUPOS[i : i + 4] for i in range(0, 12, 4)]
        for row in rows:
            cols = st.columns(4)
            for col, g in zip(cols, row):
                picks = st.session_state.grupos.get(g, {})
                p = picks.get("primeiro")
                s = picks.get("segundo")
                with col:
                    with st.container(border=True):
                        st.caption(f"Grupo {g}")
                        st.markdown(f"🥇 {display_time(p)}" if p else "🥇 —")
                        st.markdown(f"🥈 {display_time(s)}" if s else "🥈 —")
    else:
        st.info("Nenhum grupo preenchido ainda.")

    st.divider()

    # ── Terceiros summary ──────────────────────────────────────────────────────
    terceiros = st.session_state.terceiros
    st.markdown(f"### 🥉 Terceiros Lugares  —  {len(terceiros)}/8 selecionados")

    if terceiros:
        cols = st.columns(min(len(terceiros), 8))
        for col, g in zip(cols, terceiros):
            with col:
                st.markdown(f"**3º Grupo {g}**")
    else:
        st.info("Nenhum terceiro selecionado ainda.")

    st.divider()

    # ── Mata-Mata summary ──────────────────────────────────────────────────────
    mm = st.session_state.mata_mata
    campeao = mm.get("campeao")
    terceiro_lugar = mm.get("terceiro")

    oitavas_count   = len(mm.get("oitavas",   {}))
    dezesseis_count = len(mm.get("dezesseis", {}))
    quartas_count   = len(mm.get("quartas",   {}))
    semis_count     = len(mm.get("semis",     {}))

    st.markdown(
        f"### ⚔️ Mata-Mata  —  "
        f"{oitavas_count}/16 · {dezesseis_count}/8 · {quartas_count}/4 · {semis_count}/2"
    )

    if campeao or terceiro_lugar:
        c1, c2 = st.columns(2)
        with c1:
            with st.container(border=True):
                st.markdown("### 🏆 Campeão")
                st.markdown(f"## {display_time(campeao)}" if campeao else "—")
        with c2:
            with st.container(border=True):
                st.markdown("### 🥉 3º Lugar")
                st.markdown(f"## {display_time(terceiro_lugar)}" if terceiro_lugar else "—")
    else:
        st.info("Mata-mata não preenchido ainda.")

    # Finalist summary
    sf1_w = mm.get("semis", {}).get(101)
    sf2_w = mm.get("semis", {}).get(102)
    if sf1_w or sf2_w:
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            st.caption("Finalista 1")
            st.markdown(f"**{display_time(sf1_w)}**")
        with c2:
            st.caption("Finalista 2")
            st.markdown(f"**{display_time(sf2_w)}**")

# ── Tab: Participantes ────────────────────────────────────────────────────────
with tab_todos:
    st.markdown("### 👥 Todos os Bolões Salvos")

    if st.button("🔄 Atualizar lista", use_container_width=False):
        st.cache_data.clear()

    with st.spinner("Carregando participantes..."):
        boloes = list_boloes()

    if not boloes:
        st.info("Nenhum bolão salvo ainda. Seja o primeiro!")
    else:
        st.caption(f"{len(boloes)} participante(s) cadastrado(s)")
        for b in boloes:
            campeao_b = b.get("mata_mata", {}).get("campeao")
            terceiro_b = b.get("mata_mata", {}).get("terceiro")
            updated = b.get("updated_at", "")[:10]

            with st.container(border=True):
                c1, c2, c3, c4 = st.columns([3, 3, 3, 2])
                with c1:
                    is_me = b["participante"] == nome
                    label = f"**{b['participante']}**" + (" 👈 você" if is_me else "")
                    st.markdown(label)
                with c2:
                    st.caption("Campeão")
                    st.markdown(display_time(campeao_b) if campeao_b else "—")
                with c3:
                    st.caption("3º Lugar")
                    st.markdown(display_time(terceiro_b) if terceiro_b else "—")
                with c4:
                    st.caption("Atualizado")
                    st.markdown(updated or "—")
