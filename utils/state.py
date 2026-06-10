import streamlit as st

from data.times import GRUPOS, TIMES_POR_CODIGO


# ── Initialization ──────────────────────────────────────────────────────────

def init_state() -> None:
    st.session_state.setdefault("participante", "")
    st.session_state.setdefault("telefone", "")
    st.session_state.setdefault("email", "")
    st.session_state.setdefault("_bolao_loaded", "")
    st.session_state.setdefault(
        "grupos",
        {g: {"primeiro": None, "segundo": None} for g in GRUPOS},
    )
    st.session_state.setdefault("terceiros", [])  # list of group letters, max 8
    st.session_state.setdefault(
        "mata_mata",
        {
            "oitavas":   {},
            "dezesseis": {},
            "quartas":   {},
            "semis":     {},
            "terceiro":  None,
            "campeao":   None,
        },
    )


# ── Display helpers ──────────────────────────────────────────────────────────

def display_time(codigo: str | None) -> str:
    """Human-readable label for a team code or bracket placeholder."""
    if codigo is None:
        return "A definir"
    if codigo.startswith("3rd_") and len(codigo) == 6:
        return f"🔵 3º Grupo {codigo[4]}"
    t = TIMES_POR_CODIGO.get(codigo)
    return f"{t['bandeira']} {t['nome']}" if t else codigo


# ── Group helpers ────────────────────────────────────────────────────────────

def grupos_completos() -> int:
    return sum(
        1
        for g in st.session_state.grupos.values()
        if g.get("primeiro") and g.get("segundo")
    )


# ── Progress ─────────────────────────────────────────────────────────────────

def calcular_progresso() -> int:
    g = grupos_completos() / 12 * 40

    n_terceiros = len(st.session_state.terceiros)
    t = (n_terceiros / 8 * 20) if grupos_completos() == 12 else 0

    mm = st.session_state.mata_mata
    total_jogos = 16 + 8 + 4 + 2 + 1 + 1
    filled = (
        len(mm.get("oitavas", {}))
        + len(mm.get("dezesseis", {}))
        + len(mm.get("quartas", {}))
        + len(mm.get("semis", {}))
        + (1 if mm.get("terceiro") else 0)
        + (1 if mm.get("campeao") else 0)
    )
    m = filled / total_jogos * 40

    return int(g + t + m)


# ── Bracket resolution ───────────────────────────────────────────────────────

def resolve_bracket_source(source: str, terceiros_assignment: dict) -> str | None:
    """
    Resolves a bracket source string to a team code (or placeholder like "3rd_A").

    source:
      "1X"       → winner of group X
      "2X"       → runner-up of group X
      "3rd_XXXX" → third-place slot (resolved via terceiros_assignment)
      "WXX"      → winner of match XX (looked up in mata_mata)
      "LXX"      → loser of match XX  (needs the match's two teams)
    """
    from data.bracket import MATCH_ID_PARA_RODADA

    grupos = st.session_state.grupos
    mm = st.session_state.mata_mata

    if len(source) == 2 and source[0] == "1":
        return grupos.get(source[1], {}).get("primeiro")

    if len(source) == 2 and source[0] == "2":
        return grupos.get(source[1], {}).get("segundo")

    if source.startswith("3rd_"):
        grupo = terceiros_assignment.get(source)
        return f"3rd_{grupo}" if grupo else None

    if source.startswith("W"):
        match_id = int(source[1:])
        rodada = MATCH_ID_PARA_RODADA.get(match_id)
        if rodada in ("terceiro", "campeao"):
            return mm.get(rodada)
        return mm.get(rodada, {}).get(match_id) if rodada else None

    if source.startswith("L"):
        # Used only for the 3rd-place match (losers of semi-finals 101/102)
        match_id = int(source[1:])
        return _find_loser(match_id, terceiros_assignment)

    return None


def _find_loser(semi_id: int, terceiros_assignment: dict) -> str | None:
    """Returns the loser of semi-final match 101 or 102."""
    from data.bracket import SEMIS, QUARTAS

    semi = next((s for s in SEMIS if s["id"] == semi_id), None)
    if not semi:
        return None

    time_a = resolve_bracket_source(semi["lado_a"], terceiros_assignment)
    time_b = resolve_bracket_source(semi["lado_b"], terceiros_assignment)
    winner = st.session_state.mata_mata.get("semis", {}).get(semi_id)

    if winner and time_a and time_b:
        return time_b if winner == time_a else time_a
    return None


# ── State mutation ────────────────────────────────────────────────────────────

def clear_downstream(from_section: str) -> None:
    """Clear state downstream of a changed section."""
    if from_section == "grupos":
        # Clear widget keys for group selectboxes
        for g in GRUPOS:
            for pos in ("1", "2"):
                st.session_state.pop(f"grp_{g}_{pos}", None)
        st.session_state.terceiros = []
        _reset_mata_mata()

    elif from_section == "terceiros":
        _reset_mata_mata()


def _reset_mata_mata() -> None:
    st.session_state.mata_mata = {
        "oitavas":   {},
        "dezesseis": {},
        "quartas":   {},
        "semis":     {},
        "terceiro":  None,
        "campeao":   None,
    }
