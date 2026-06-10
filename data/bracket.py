# FIFA World Cup 2026 - Bracket structure
# Source notation:
#   "1X"        → winner of group X
#   "2X"        → runner-up of group X
#   "3rd_XXXX"  → third-place slot (eligible groups listed after 3rd_)
#   "WXX"       → winner of match XX
#   "LXX"       → loser of match XX

# Round of 32 (matches 73-88)
OITAVAS = [
    {"id": 73,  "lado_a": "2A",        "lado_b": "2B"},
    {"id": 74,  "lado_a": "1E",        "lado_b": "3rd_ABCDF"},
    {"id": 75,  "lado_a": "1F",        "lado_b": "2C"},
    {"id": 76,  "lado_a": "1C",        "lado_b": "2F"},
    {"id": 77,  "lado_a": "1I",        "lado_b": "3rd_CDFGH"},
    {"id": 78,  "lado_a": "2E",        "lado_b": "2I"},
    {"id": 79,  "lado_a": "1A",        "lado_b": "3rd_CEFHI"},
    {"id": 80,  "lado_a": "1L",        "lado_b": "3rd_EHIJK"},
    {"id": 81,  "lado_a": "1D",        "lado_b": "3rd_BEFIJ"},
    {"id": 82,  "lado_a": "1G",        "lado_b": "3rd_AEHIJ"},
    {"id": 83,  "lado_a": "2K",        "lado_b": "2L"},
    {"id": 84,  "lado_a": "1H",        "lado_b": "2J"},
    {"id": 85,  "lado_a": "1B",        "lado_b": "3rd_EFGIJ"},
    {"id": 86,  "lado_a": "1J",        "lado_b": "2H"},
    {"id": 87,  "lado_a": "1K",        "lado_b": "3rd_DEIJL"},
    {"id": 88,  "lado_a": "2D",        "lado_b": "2G"},
]

# Third-place slots → eligible group letters
SLOTS_TERCEIROS: dict[str, list[str]] = {
    "3rd_ABCDF": list("ABCDF"),
    "3rd_CDFGH": list("CDFGH"),
    "3rd_CEFHI": list("CEFHI"),
    "3rd_EHIJK": list("EHIJK"),
    "3rd_BEFIJ": list("BEFIJ"),
    "3rd_AEHIJ": list("AEHIJ"),
    "3rd_EFGIJ": list("EFGIJ"),
    "3rd_DEIJL": list("DEIJL"),
}

# Round of 16 (matches 89-96)
DEZESSEIS = [
    {"id": 89, "lado_a": "W74", "lado_b": "W77"},
    {"id": 90, "lado_a": "W73", "lado_b": "W75"},
    {"id": 91, "lado_a": "W76", "lado_b": "W78"},
    {"id": 92, "lado_a": "W79", "lado_b": "W80"},
    {"id": 93, "lado_a": "W83", "lado_b": "W84"},
    {"id": 94, "lado_a": "W81", "lado_b": "W82"},
    {"id": 95, "lado_a": "W86", "lado_b": "W88"},
    {"id": 96, "lado_a": "W85", "lado_b": "W87"},
]

# Quarter-finals (matches 97-100)
QUARTAS = [
    {"id": 97,  "lado_a": "W89", "lado_b": "W90"},
    {"id": 98,  "lado_a": "W93", "lado_b": "W94"},
    {"id": 99,  "lado_a": "W91", "lado_b": "W92"},
    {"id": 100, "lado_a": "W95", "lado_b": "W96"},
]

# Semi-finals (matches 101-102)
SEMIS = [
    {"id": 101, "lado_a": "W97",  "lado_b": "W98"},
    {"id": 102, "lado_a": "W99",  "lado_b": "W100"},
]

# Third-place match (103) and Final (104)
TERCEIRO_LUGAR = {"id": 103, "lado_a": "L101", "lado_b": "L102"}
FINAL          = {"id": 104, "lado_a": "W101", "lado_b": "W102"}

# All rounds in order (for iteration)
TODAS_AS_RODADAS = {
    "oitavas":   OITAVAS,
    "dezesseis": DEZESSEIS,
    "quartas":   QUARTAS,
    "semis":     SEMIS,
}

MATCH_ID_PARA_RODADA: dict[int, str] = {}
for _rodada, _jogos in TODAS_AS_RODADAS.items():
    for _j in _jogos:
        MATCH_ID_PARA_RODADA[_j["id"]] = _rodada
MATCH_ID_PARA_RODADA[103] = "terceiro"
MATCH_ID_PARA_RODADA[104] = "campeao"


def assign_terceiros(grupos_selecionados: list[str]) -> dict[str, str]:
    """
    Assigns 8 qualifying third-place teams to their bracket slots via backtracking.
    grupos_selecionados: list of 8 group letters
    Returns: {slot_id: group_letter} or {} if no valid assignment found.
    """
    selected = set(grupos_selecionados)
    slots = list(SLOTS_TERCEIROS.items())
    assignment: dict[str, str] = {}

    def backtrack(idx: int, remaining: set) -> bool:
        if idx == len(slots):
            return len(remaining) == 0
        slot_id, eligible = slots[idx]
        for grupo in eligible:
            if grupo in remaining:
                assignment[slot_id] = grupo
                remaining.discard(grupo)
                if backtrack(idx + 1, remaining):
                    return True
                remaining.add(grupo)
                del assignment[slot_id]
        return False

    backtrack(0, selected.copy())
    return assignment
