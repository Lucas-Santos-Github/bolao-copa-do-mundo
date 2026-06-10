import streamlit as st

from data.times import GRUPOS, TIMES_POR_CODIGO, TIMES_POR_GRUPO
from utils.state import grupos_completos

st.header("🥉 Terceiros Lugares")
st.caption(
    "Dos 12 terceiros colocados (um por grupo), selecione os **8 que avançam** para o mata-mata."
)

if not st.session_state.get("participante"):
    st.warning("👈 Digite seu nome na barra lateral para começar.")
    st.stop()

if grupos_completos() < 12:
    st.warning(
        f"⏳ Preencha todos os grupos primeiro. "
        f"({grupos_completos()}/12 completos — vá para **Fase de Grupos**)"
    )
    st.stop()

# Build list of 3rd-place representations (one per group)
# In this bolão, "3rd-place of group X" = the group position, not a specific team,
# because we only predicted 1st and 2nd.
terceiros_grupos = GRUPOS  # All 12 groups have a 3rd-place team

# Find the teams NOT picked as 1st or 2nd (for display hint)
def get_possiveis_terceiros(grupo: str) -> list[str]:
    picks = st.session_state.grupos.get(grupo, {})
    p, s = picks.get("primeiro"), picks.get("segundo")
    todos = [t["codigo"] for t in TIMES_POR_GRUPO.get(grupo, [])]
    return [c for c in todos if c not in (p, s)]


selecionados: list[str] = st.session_state.terceiros
MAX = 8

# Counter placeholders — filled AFTER reading the checkboxes below, so they always
# reflect the current selection (and not the previous run's saved state).
contador_ph = st.empty()
aviso_ph = st.empty()

st.divider()

# Grid: 4 columns
rows = [GRUPOS[i : i + 4] for i in range(0, 12, 4)]
novos_selecionados: list[str] = []

for row in rows:
    cols = st.columns(4)
    for col, g in zip(cols, row):
        possiveis = get_possiveis_terceiros(g)
        hints = " ou ".join(
            f"{TIMES_POR_CODIGO[c]['bandeira']} {TIMES_POR_CODIGO[c]['nome']}"
            for c in possiveis
        )

        with col:
            with st.container(border=True):
                checked = st.checkbox(
                    f"**3º Grupo {g}**",
                    value=(g in selecionados),
                    key=f"3rd_{g}",
                )
                st.caption(hints)
                if checked:
                    novos_selecionados.append(g)

# Save to state (only if actually changed, to avoid clearing downstream needlessly)
if set(novos_selecionados) != set(selecionados):
    st.session_state.terceiros = novos_selecionados
    # Clear mata-mata since bracket teams changed
    st.session_state.mata_mata = {
        "oitavas": {}, "dezesseis": {}, "quartas": {},
        "semis": {}, "terceiro": None, "campeao": None,
    }

# Fill the counter now that we know the current selection (top-of-page placeholders).
n = len(novos_selecionados)
cor = "green" if n == MAX else ("orange" if n > 0 else "gray")
contador_ph.markdown(
    f"<h4 style='color:{cor}'>{n} de {MAX} selecionados</h4>",
    unsafe_allow_html=True,
)
if n > MAX:
    aviso_ph.error(f"Você selecionou {n} grupos. Desmarque {n - MAX} para continuar.")

st.divider()

n_final = len(novos_selecionados)
if n_final == MAX:
    st.success("✅ 8 terceiros selecionados! Avance para o **Mata-Mata**.")
elif n_final > MAX:
    st.error(f"Desmarque {n_final - MAX} grupo(s) — só 8 podem avançar.")
else:
    st.info(f"Selecione mais {MAX - n_final} grupo(s).")
