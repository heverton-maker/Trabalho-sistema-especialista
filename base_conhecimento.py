
produtos = {
    # NOTEBOOKS 
    "note_basico": {
        "categoria": "Notebook", "nome": "Acer Aspire", "preco": 2200, 
        "foco": "Estudos e Pacote Office", "gpu": "nao", "portabilidade": "alta"
    },
    "note_medio": {
        "categoria": "Notebook", "nome": "Dell Inspiron", "preco": 4500, 
        "foco": "Trabalho e Programação", "gpu": "nao", "portabilidade": "alta"
    },
    "note_gamer": {
        "categoria": "Notebook", "nome": "Dell G15", "preco": 5500, 
        "foco": "Jogos e Uso Híbrido", "gpu": "sim", "portabilidade": "media"
    },
    "macbook": {
        "categoria": "Notebook", "nome": "MacBook Air M3", "preco": 8500, 
        "foco": "Alta Performance e Mobilidade", "gpu": "nao", "portabilidade": "alta"
    },

    # DESKTOPS 
    "pc_basico": {
        "categoria": "Desktop", "nome": "PC Positivo Master", "preco": 1800, 
        "foco": "Estudos (Fixo)", "gpu": "nao", "portabilidade": "nula"
    },
    "pc_trabalho": {
        "categoria": "Desktop", "nome": "PC Workstation", "preco": 4000, 
        "foco": "Edição e Produtividade", "gpu": "nao", "portabilidade": "nula"
    },
    "pc_gamer": {
        "categoria": "Desktop", "nome": "PC Gamer RTX 4070", "preco": 8000, 
        "foco": "Alta Performance", "gpu": "sim", "portabilidade": "nula"
    },

    # CONSOLES 
    "xbox_s": {
        "categoria": "Console", "nome": "Xbox Series S", "preco": 2500, 
        "foco": "Jogos com Custo-Benefício", "gpu": "sim", "portabilidade": "baixa"
    },
    "xbox_x": {
        "categoria": "Console", "nome": "Xbox Series X", "preco": 4500, 
        "foco": "Jogos em 4K", "gpu": "sim", "portabilidade": "baixa"
    }
}


regras = [

    # DEDUÇÃO DO ORÇAMENTO 

    {"id": "R_ORC1", "SE": {"dinheiro_min": 1800, "dinheiro_max": 3000}, "ENTAO": {"orcamento": "baixo"}},
    {"id": "R_ORC2", "SE": {"dinheiro_min": 3001, "dinheiro_max": 6000}, "ENTAO": {"orcamento": "medio"}},
    {"id": "R_ORC3", "SE": {"dinheiro_min": 6001, "dinheiro_max": 99999}, "ENTAO": {"orcamento": "alto"}},


    # DEDUÇÃO DE REQUISITOS FÍSICOS E GRÁFICOS

    {"id": "R1", "SE": {"mobilidade": "mobile"}, "ENTAO": {"formato": "notebook"}},
    {"id": "R2", "SE": {"mobilidade": "fixo"},   "ENTAO": {"formato": "desktop_ou_console"}},

    {"id": "R3", "SE": {"uso": "jogos"},    "ENTAO": {"precisa_gpu": "sim", "foco": "diversao"}},
    {"id": "R4", "SE": {"uso": "hibrido"},  "ENTAO": {"precisa_gpu": "sim", "foco": "produtividade"}},
    {"id": "R5", "SE": {"uso": "trabalho"}, "ENTAO": {"precisa_gpu": "nao", "foco": "produtividade"}},
    {"id": "R6", "SE": {"uso": "estudos"},  "ENTAO": {"precisa_gpu": "nao", "foco": "basico"}},

    
    # DEDUÇÃO DO PERFIL DA MÁQUINA
    
    {"id": "R7", "SE": {"formato": "notebook", "precisa_gpu": "nao", "foco": "basico"},        "ENTAO": {"perfil": "notebook_basico"}},
    {"id": "R8", "SE": {"formato": "notebook", "precisa_gpu": "nao", "foco": "produtividade"}, "ENTAO": {"perfil": "notebook_trabalho"}},
    {"id": "R9", "SE": {"formato": "notebook", "precisa_gpu": "sim"},                          "ENTAO": {"perfil": "notebook_gamer"}},

    {"id": "R10", "SE": {"formato": "desktop_ou_console", "precisa_gpu": "nao", "foco": "basico"},        "ENTAO": {"perfil": "pc_basico"}},
    {"id": "R11", "SE": {"formato": "desktop_ou_console", "precisa_gpu": "nao", "foco": "produtividade"}, "ENTAO": {"perfil": "pc_trabalho"}},
    {"id": "R12", "SE": {"formato": "desktop_ou_console", "precisa_gpu": "sim", "foco": "produtividade"}, "ENTAO": {"perfil": "pc_gamer"}},
    
    {"id": "R13", "SE": {"formato": "desktop_ou_console", "precisa_gpu": "sim", "foco": "diversao"},      "ENTAO": {"perfil": "console"}},

   
    # RECOMENDAÇÃO FINAL (Perfil + Orçamento)
    

    # Casos de Notebook Básico / Trabalho
    {"id": "R14", "SE": {"perfil": "notebook_basico", "orcamento": "baixo"}, "ENTAO": {"resultado": "note_basico"}},
    {"id": "R15", "SE": {"perfil": "notebook_basico", "orcamento": "medio"}, "ENTAO": {"resultado": "note_medio"}},
    {"id": "R16", "SE": {"perfil": "notebook_basico", "orcamento": "alto"},  "ENTAO": {"resultado": "macbook"}},
    
    {"id": "R17", "SE": {"perfil": "notebook_trabalho", "orcamento": "baixo"}, "ENTAO": {"resultado": "note_basico"}},
    {"id": "R18", "SE": {"perfil": "notebook_trabalho", "orcamento": "medio"}, "ENTAO": {"resultado": "note_medio"}},
    {"id": "R19", "SE": {"perfil": "notebook_trabalho", "orcamento": "alto"},  "ENTAO": {"resultado": "macbook"}},

    # Casos de Notebook Gamer 
    {"id": "R20", "SE": {"perfil": "notebook_gamer", "orcamento": "baixo"}, "ENTAO": {"resultado": "nenhum", "motivo": "Orçamento incompatível para notebook com placa de vídeo."}},
    {"id": "R21", "SE": {"perfil": "notebook_gamer", "orcamento": "medio"}, "ENTAO": {"resultado": "note_gamer"}},
    {"id": "R22", "SE": {"perfil": "notebook_gamer", "orcamento": "alto"},  "ENTAO": {"resultado": "note_gamer"}},
    
    # Casos de PC Básico / Trabalho
    {"id": "R23", "SE": {"perfil": "pc_basico", "orcamento": "baixo"}, "ENTAO": {"resultado": "pc_basico"}},
    {"id": "R24", "SE": {"perfil": "pc_basico", "orcamento": "medio"}, "ENTAO": {"resultado": "pc_trabalho"}},
    {"id": "R25", "SE": {"perfil": "pc_basico", "orcamento": "alto"},  "ENTAO": {"resultado": "pc_trabalho"}},

    {"id": "R26", "SE": {"perfil": "pc_trabalho", "orcamento": "baixo"}, "ENTAO": {"resultado": "pc_basico"}},
    {"id": "R27", "SE": {"perfil": "pc_trabalho", "orcamento": "medio"}, "ENTAO": {"resultado": "pc_trabalho"}},
    {"id": "R28", "SE": {"perfil": "pc_trabalho", "orcamento": "alto"},  "ENTAO": {"resultado": "pc_trabalho"}},

    # Casos de PC Gamer / Console
    {"id": "R29", "SE": {"perfil": "pc_gamer", "orcamento": "baixo"}, "ENTAO": {"resultado": "nenhum", "motivo": "Orçamento insuficiente para montar um PC voltado para alta produtividade gráfica."}},
    {"id": "R30", "SE": {"perfil": "pc_gamer", "orcamento": "medio"}, "ENTAO": {"resultado": "nenhum", "motivo": "Orçamento insuficiente para um PC Gamer. Considere um Console."}},
    {"id": "R31", "SE": {"perfil": "pc_gamer", "orcamento": "alto"},  "ENTAO": {"resultado": "pc_gamer"}},

    {"id": "R32", "SE": {"perfil": "console", "orcamento": "baixo"}, "ENTAO": {"resultado": "xbox_s"}},
    {"id": "R33", "SE": {"perfil": "console", "orcamento": "medio"}, "ENTAO": {"resultado": "xbox_x"}},
    {"id": "R34", "SE": {"perfil": "console", "orcamento": "alto"},  "ENTAO": {"resultado": "pc_gamer", "motivo": "Com seu orçamento alto, um PC Gamer oferece a mesma diversão do console, mas com mais versatilidade."}}
]