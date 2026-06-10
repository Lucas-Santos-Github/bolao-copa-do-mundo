TIMES = [
    # Grupo A
    {"codigo": "MEX", "nome": "México",               "bandeira": "🇲🇽", "grupo": "A"},
    {"codigo": "ZAF", "nome": "África do Sul",        "bandeira": "🇿🇦", "grupo": "A"},
    {"codigo": "KOR", "nome": "Coreia do Sul",        "bandeira": "🇰🇷", "grupo": "A"},
    {"codigo": "CZE", "nome": "Chéquia",              "bandeira": "🇨🇿", "grupo": "A"},
    # Grupo B
    {"codigo": "CAN", "nome": "Canadá",               "bandeira": "🇨🇦", "grupo": "B"},
    {"codigo": "SUI", "nome": "Suíça",                "bandeira": "🇨🇭", "grupo": "B"},
    {"codigo": "QAT", "nome": "Catar",                "bandeira": "🇶🇦", "grupo": "B"},
    {"codigo": "BIH", "nome": "Bósnia e Herzegovina", "bandeira": "🇧🇦", "grupo": "B"},
    # Grupo C
    {"codigo": "BRA", "nome": "Brasil",               "bandeira": "🇧🇷", "grupo": "C"},
    {"codigo": "MAR", "nome": "Marrocos",             "bandeira": "🇲🇦", "grupo": "C"},
    {"codigo": "HAI", "nome": "Haiti",                "bandeira": "🇭🇹", "grupo": "C"},
    {"codigo": "SCO", "nome": "Escócia",              "bandeira": "🏴󠁧󠁢󠁳󠁣󠁴󠁿", "grupo": "C"},
    # Grupo D
    {"codigo": "USA", "nome": "Estados Unidos",       "bandeira": "🇺🇸", "grupo": "D"},
    {"codigo": "PAR", "nome": "Paraguai",             "bandeira": "🇵🇾", "grupo": "D"},
    {"codigo": "AUS", "nome": "Austrália",            "bandeira": "🇦🇺", "grupo": "D"},
    {"codigo": "TUR", "nome": "Turquia",              "bandeira": "🇹🇷", "grupo": "D"},
    # Grupo E
    {"codigo": "GER", "nome": "Alemanha",             "bandeira": "🇩🇪", "grupo": "E"},
    {"codigo": "CUW", "nome": "Curaçao",              "bandeira": "🇨🇼", "grupo": "E"},
    {"codigo": "CIV", "nome": "Costa do Marfim",      "bandeira": "🇨🇮", "grupo": "E"},
    {"codigo": "ECU", "nome": "Equador",              "bandeira": "🇪🇨", "grupo": "E"},
    # Grupo F
    {"codigo": "NED", "nome": "Países Baixos",        "bandeira": "🇳🇱", "grupo": "F"},
    {"codigo": "JPN", "nome": "Japão",                "bandeira": "🇯🇵", "grupo": "F"},
    {"codigo": "TUN", "nome": "Tunísia",              "bandeira": "🇹🇳", "grupo": "F"},
    {"codigo": "SWE", "nome": "Suécia",               "bandeira": "🇸🇪", "grupo": "F"},
    # Grupo G
    {"codigo": "BEL", "nome": "Bélgica",              "bandeira": "🇧🇪", "grupo": "G"},
    {"codigo": "EGY", "nome": "Egito",                "bandeira": "🇪🇬", "grupo": "G"},
    {"codigo": "IRN", "nome": "Irã",                  "bandeira": "🇮🇷", "grupo": "G"},
    {"codigo": "NZL", "nome": "Nova Zelândia",        "bandeira": "🇳🇿", "grupo": "G"},
    # Grupo H
    {"codigo": "ESP", "nome": "Espanha",              "bandeira": "🇪🇸", "grupo": "H"},
    {"codigo": "CPV", "nome": "Cabo Verde",           "bandeira": "🇨🇻", "grupo": "H"},
    {"codigo": "KSA", "nome": "Arábia Saudita",       "bandeira": "🇸🇦", "grupo": "H"},
    {"codigo": "URU", "nome": "Uruguai",              "bandeira": "🇺🇾", "grupo": "H"},
    # Grupo I
    {"codigo": "FRA", "nome": "França",               "bandeira": "🇫🇷", "grupo": "I"},
    {"codigo": "SEN", "nome": "Senegal",              "bandeira": "🇸🇳", "grupo": "I"},
    {"codigo": "NOR", "nome": "Noruega",              "bandeira": "🇳🇴", "grupo": "I"},
    {"codigo": "IRQ", "nome": "Iraque",               "bandeira": "🇮🇶", "grupo": "I"},
    # Grupo J
    {"codigo": "ARG", "nome": "Argentina",            "bandeira": "🇦🇷", "grupo": "J"},
    {"codigo": "ALG", "nome": "Argélia",              "bandeira": "🇩🇿", "grupo": "J"},
    {"codigo": "AUT", "nome": "Áustria",              "bandeira": "🇦🇹", "grupo": "J"},
    {"codigo": "JOR", "nome": "Jordânia",             "bandeira": "🇯🇴", "grupo": "J"},
    # Grupo K
    {"codigo": "POR", "nome": "Portugal",             "bandeira": "🇵🇹", "grupo": "K"},
    {"codigo": "UZB", "nome": "Uzbequistão",          "bandeira": "🇺🇿", "grupo": "K"},
    {"codigo": "COL", "nome": "Colômbia",             "bandeira": "🇨🇴", "grupo": "K"},
    {"codigo": "COD", "nome": "Congo (RD)",           "bandeira": "🇨🇩", "grupo": "K"},
    # Grupo L
    {"codigo": "ENG", "nome": "Inglaterra",           "bandeira": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "grupo": "L"},
    {"codigo": "CRO", "nome": "Croácia",              "bandeira": "🇭🇷", "grupo": "L"},
    {"codigo": "GHA", "nome": "Gana",                 "bandeira": "🇬🇭", "grupo": "L"},
    {"codigo": "PAN", "nome": "Panamá",               "bandeira": "🇵🇦", "grupo": "L"},
]

GRUPOS = list("ABCDEFGHIJKL")

TIMES_POR_CODIGO: dict[str, dict] = {t["codigo"]: t for t in TIMES}

TIMES_POR_GRUPO: dict[str, list[dict]] = {}
for _t in TIMES:
    TIMES_POR_GRUPO.setdefault(_t["grupo"], []).append(_t)
