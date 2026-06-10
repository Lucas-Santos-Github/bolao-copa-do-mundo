import streamlit as st

from data.times import GRUPOS, TIMES_POR_GRUPO

st.header("🏟️ Fase de Grupos")
st.caption("Selecione o **1º e 2º lugar** de cada um dos 12 grupos.")

if not st.session_state.get("participante"):
    st.warning("👈 Digite seu nome na barra lateral para começar.")
    st.stop()

grupos_state = st.session_state.grupos

# Initialize widget keys from saved state (only if not already set by widgets)
for g in GRUPOS:
    p_key = f"grp_{g}_1"
    s_key = f"grp_{g}_2"
    if p_key not in st.session_state:
        st.session_state[p_key] = grupos_state[g].get("primeiro")
    if s_key not in st.session_state:
        st.session_state[s_key] = grupos_state[g].get("segundo")


def _fmt(x, nomes):
    return "— selecionar —" if x is None else nomes.get(x, x)


# 3 columns × 4 rows = 12 group cards
rows = [GRUPOS[i : i + 3] for i in range(0, 12, 3)]

for row in rows:
    cols = st.columns(3)
    for col, g in zip(cols, row):
        times = TIMES_POR_GRUPO[g]
        all_codes = [t["codigo"] for t in times]
        nomes = {t["codigo"]: f"{t['bandeira']} {t['nome']}" for t in times}

        with col:
            with st.container(border=True):
                st.markdown(f"### Grupo {g}")

                for t in times:
                    st.markdown(
                        f"<span style='font-size:0.85rem'>{t['bandeira']} {t['nome']}</span>",
                        unsafe_allow_html=True,
                    )

                st.divider()

                # 1st place
                p_key = f"grp_{g}_1"
                st.selectbox(
                    "🥇 1º Lugar",
                    options=[None] + all_codes,
                    format_func=lambda x, n=nomes: _fmt(x, n),
                    key=p_key,
                )
                primeiro = st.session_state[p_key]

                # 2nd place — clear if it collides with 1st (before render)
                s_key = f"grp_{g}_2"
                if st.session_state.get(s_key) == primeiro and primeiro is not None:
                    st.session_state[s_key] = None

                opcoes_2 = [c for c in all_codes if c != primeiro]
                st.selectbox(
                    "🥈 2º Lugar",
                    options=[None] + opcoes_2,
                    format_func=lambda x, n=nomes: _fmt(x, n),
                    key=s_key,
                )
                segundo = st.session_state[s_key]

                # Show implied 3rd / 4th
                restantes = sorted(set(all_codes) - {primeiro, segundo} - {None})
                if restantes:
                    nomes_rest = " · ".join(nomes[c].split(" ", 1)[1] for c in restantes)
                    st.caption(f"3º/4º: {nomes_rest}")

# Sync all widget keys → grupos dict (reading only, no widget modification)
changed = False
for g in GRUPOS:
    novo_p = st.session_state.get(f"grp_{g}_1")
    novo_s = st.session_state.get(f"grp_{g}_2")
    if (
        grupos_state[g].get("primeiro") != novo_p
        or grupos_state[g].get("segundo") != novo_s
    ):
        grupos_state[g] = {"primeiro": novo_p, "segundo": novo_s}
        changed = True

if changed:
    # Clear downstream state when groups change
    st.session_state.terceiros = []
    st.session_state.mata_mata = {
        "oitavas": {}, "dezesseis": {}, "quartas": {},
        "semis": {}, "terceiro": None, "campeao": None,
    }

# Footer summary
completos = sum(1 for g in grupos_state.values() if g.get("primeiro") and g.get("segundo"))
st.divider()
if completos == 12:
    st.success("✅ Todos os 12 grupos preenchidos! Avance para **Terceiros Lugares**.")
else:
    st.info(f"Grupos preenchidos: **{completos} / 12**")
