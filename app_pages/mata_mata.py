import streamlit as st

from data.bracket import (
    DEZESSEIS,
    FINAL,
    MATCH_ID_PARA_RODADA,
    OITAVAS,
    QUARTAS,
    SEMIS,
    TERCEIRO_LUGAR,
    assign_terceiros,
)
from utils.state import display_time, grupos_completos

st.header("⚔️ Mata-Mata")
st.caption("Preencha os vencedores de cada jogo, da Fase de 32 até a Final.")

if not st.session_state.get("participante"):
    st.warning("👈 Digite seu nome na barra lateral para começar.")
    st.stop()

if grupos_completos() < 12:
    st.warning("⏳ Preencha todos os 12 grupos primeiro (Fase de Grupos).")
    st.stop()

if len(st.session_state.terceiros) < 8:
    st.warning("⏳ Selecione os 8 terceiros que avançam (Terceiros Lugares).")
    st.stop()

# ── Bracket resolution ────────────────────────────────────────────────────────
terceiros_assignment = assign_terceiros(st.session_state.terceiros)
mm_saved = st.session_state.mata_mata  # previous-run state (for initialization only)


def resolve_live(source: str) -> str | None:
    """Reads LIVE widget state — no 1-run lag on cascaded picks."""
    grupos = st.session_state.grupos

    if len(source) == 2 and source[0] == "1":
        return grupos.get(source[1], {}).get("primeiro")
    if len(source) == 2 and source[0] == "2":
        return grupos.get(source[1], {}).get("segundo")
    if source.startswith("3rd_"):
        g = terceiros_assignment.get(source)
        return f"3rd_{g}" if g else None
    if source.startswith("W"):
        mid = int(source[1:])
        rodada = MATCH_ID_PARA_RODADA.get(mid)
        if rodada:
            return st.session_state.get(f"mm_{rodada}_{mid}")
    if source.startswith("L"):
        mid = int(source[1:])
        sf = next((s for s in SEMIS if s["id"] == mid), None)
        if sf:
            winner = st.session_state.get(f"mm_semis_{mid}")
            ta = resolve_live(sf["lado_a"])
            tb = resolve_live(sf["lado_b"])
            if winner and ta and tb:
                return tb if winner == ta else ta
    return None


def render_jogo(rodada: str, jogo: dict) -> None:
    mid = jogo["id"]
    ta = resolve_live(jogo["lado_a"])
    tb = resolve_live(jogo["lado_b"])
    la, lb = display_time(ta), display_time(tb)
    both = ta is not None and tb is not None

    w_key = f"mm_{rodada}_{mid}"

    # Initialize from saved state (first time this key appears)
    if w_key not in st.session_state:
        saved = mm_saved.get(rodada, {})
        st.session_state[w_key] = saved.get(mid) if isinstance(saved, dict) else None

    # Invalidate stale winner if teams changed
    cur = st.session_state.get(w_key)
    if cur and both and cur not in (ta, tb):
        st.session_state[w_key] = None

    with st.container(border=True):
        st.caption(f"Jogo {mid}")
        cA, cVS, cB = st.columns([5, 1, 5])
        with cA:
            st.markdown(f"**{la}**")
        with cVS:
            st.markdown("**vs**")
        with cB:
            st.markdown(f"**{lb}**")

        if both:
            opts = [None, ta, tb]
            lbls = {None: "— selecionar vencedor —", ta: la, tb: lb}
            st.selectbox(
                "Vencedor",
                options=opts,
                format_func=lambda x: lbls.get(x, "—"),
                key=w_key,
                label_visibility="collapsed",
            )
        else:
            st.caption("⏳ Times a definir")


# ── Tabs ──────────────────────────────────────────────────────────────────────
tab_o, tab_d, tab_q, tab_s = st.tabs([
    "🔵 Fase de 32",
    "🟡 Dezesseis Avos",
    "🟠 Quartas de Final",
    "🔴 Semis + Final",
])

with tab_o:
    st.markdown("#### 16 jogos — 32 times")
    for i in range(0, 16, 2):
        c1, c2 = st.columns(2)
        with c1:
            render_jogo("oitavas", OITAVAS[i])
        with c2:
            render_jogo("oitavas", OITAVAS[i + 1])

with tab_d:
    st.markdown("#### 8 jogos — 16 times")
    for i in range(0, 8, 2):
        c1, c2 = st.columns(2)
        with c1:
            render_jogo("dezesseis", DEZESSEIS[i])
        with c2:
            render_jogo("dezesseis", DEZESSEIS[i + 1])

with tab_q:
    st.markdown("#### 4 jogos — 8 times")
    for i in range(0, 4, 2):
        c1, c2 = st.columns(2)
        with c1:
            render_jogo("quartas", QUARTAS[i])
        with c2:
            render_jogo("quartas", QUARTAS[i + 1])

with tab_s:
    st.markdown("#### Semifinais")
    c1, c2 = st.columns(2)
    with c1:
        render_jogo("semis", SEMIS[0])
    with c2:
        render_jogo("semis", SEMIS[1])

    st.divider()

    # 3rd-place match (losers of semis)
    st.markdown("#### 🥉 Disputa de 3º Lugar — Jogo 103")
    loser_101 = resolve_live("L101")
    loser_102 = resolve_live("L102")

    w3 = "mm_terceiro_103"
    if w3 not in st.session_state:
        st.session_state[w3] = mm_saved.get("terceiro")
    cur3 = st.session_state.get(w3)
    if cur3 and loser_101 and loser_102 and cur3 not in (loser_101, loser_102):
        st.session_state[w3] = None

    with st.container(border=True):
        st.caption("Jogo 103 · 3º Lugar")
        cA, cVS, cB = st.columns([5, 1, 5])
        with cA:
            st.markdown(f"**{display_time(loser_101)}**")
        with cVS:
            st.markdown("**vs**")
        with cB:
            st.markdown(f"**{display_time(loser_102)}**")

        if loser_101 and loser_102:
            opts3 = [None, loser_101, loser_102]
            lbls3 = {None: "— selecionar —", loser_101: display_time(loser_101), loser_102: display_time(loser_102)}
            st.selectbox(
                "3º Lugar",
                options=opts3,
                format_func=lambda x: lbls3.get(x, "—"),
                key=w3,
                label_visibility="collapsed",
            )
        else:
            st.caption("⏳ Complete as semifinais para desbloquear.")

    st.divider()
    st.markdown("#### 🏆 Final — Jogo 104 · 19 jul · MetLife Stadium")

    sf1_w = resolve_live("W101")
    sf2_w = resolve_live("W102")
    wf = "mm_campeao_104"
    if wf not in st.session_state:
        st.session_state[wf] = mm_saved.get("campeao")
    curf = st.session_state.get(wf)
    if curf and sf1_w and sf2_w and curf not in (sf1_w, sf2_w):
        st.session_state[wf] = None

    with st.container(border=True):
        st.caption("Final — Jogo 104")
        cA, cVS, cB = st.columns([5, 1, 5])
        with cA:
            st.markdown(f"**{display_time(sf1_w)}**")
        with cVS:
            st.markdown("**vs**")
        with cB:
            st.markdown(f"**{display_time(sf2_w)}**")

        if sf1_w and sf2_w:
            optsf = [None, sf1_w, sf2_w]
            lblsf = {None: "— selecionar campeão —", sf1_w: display_time(sf1_w), sf2_w: display_time(sf2_w)}
            st.selectbox(
                "Campeão",
                options=optsf,
                format_func=lambda x: lblsf.get(x, "—"),
                key=wf,
                label_visibility="collapsed",
            )
        else:
            st.caption("⏳ Complete as semifinais para desbloquear.")

# ── Sync live widget state → mata_mata dict ──────────────────────────────────
rodadas_jogos = {
    "oitavas":   OITAVAS,
    "dezesseis": DEZESSEIS,
    "quartas":   QUARTAS,
    "semis":     SEMIS,
}
new_mm: dict = {"oitavas": {}, "dezesseis": {}, "quartas": {}, "semis": {}, "terceiro": None, "campeao": None}

for rodada, jogos in rodadas_jogos.items():
    for j in jogos:
        val = st.session_state.get(f"mm_{rodada}_{j['id']}")
        if val:
            new_mm[rodada][j["id"]] = val

new_mm["terceiro"] = st.session_state.get("mm_terceiro_103")
new_mm["campeao"]  = st.session_state.get("mm_campeao_104")

st.session_state.mata_mata = new_mm

# Progress hint
campeao = new_mm.get("campeao")
if campeao:
    st.success(f"🏆 Seu campeão: **{display_time(campeao)}**  — Salve em **Meu Bolão**!")
