from base_conhecimento import regras

# resultado_motor <- é a variavel que armagena a memoria retornada pelo inferir_recomendacao( no main.py)



def inferir_recomendacao(dados_cliente):
    memoria = dados_cliente.copy()

    regra_ORCAMENTO(memoria)
    regra_REQUISITOS_FISICOS(memoria)
    regra_REQUISITOS_GRAFICOS(memoria)
    DEDUCAO_DO_PERFIL(memoria)
    regra_RECOMENDAÇÃO_FINAL(memoria)

    return memoria



    
def regra_ORCAMENTO(memoria):
    
    ORCAMENTO = memoria.get("dinheiro")
    
    if ORCAMENTO >= 1800 and ORCAMENTO <= 3000:
        memoria["orcamento"] = "baixo"

    elif ORCAMENTO >= 3001 and ORCAMENTO <= 6000:
        memoria["orcamento"] = "medio"

    elif ORCAMENTO >= 6001 and ORCAMENTO <= 99999:
        memoria["orcamento"] = "alto"



def regra_REQUISITOS_FISICOS(memoria):

    FISICOS = memoria.get("mobilidade")
    
    if FISICOS == "mobile":
        memoria["formato"] = "notebook"

    elif FISICOS == "fixo":
        memoria["formato"] = "desktop_ou_console"
    
def regra_REQUISITOS_GRAFICOS(memoria):

    GRAFICOS = memoria.get("uso")

    #verificar essa parte
    if GRAFICOS == "jogos":
        memoria["precisa_gpu"] = "sim"
        memoria["foco"] = "diversao"

    elif GRAFICOS == "hibrido":
        memoria["precisa_gpu"] = "sim"
        memoria["foco"] = "produtividade"

    elif GRAFICOS == "trabalho":
        memoria["precisa_gpu"] = "nao"
        memoria["foco"] = "produtividade"

    elif GRAFICOS == "estudos":
        memoria["precisa_gpu"] = "nao"
        memoria["foco"] = "basico"




def DEDUCAO_DO_PERFIL(memoria):

    DEDUCAO = memoria

    if DEDUCAO["formato"] == "notebook":
        if DEDUCAO["precisa_gpu"] == "nao" and DEDUCAO["foco"] == "basico":
            memoria["perfil"] = "notebook_basico"

        elif DEDUCAO["precisa_gpu"] == "nao" and DEDUCAO["produtividade"] == "produtividade":
            memoria["perfil"] = "notebook_trabalho"

        elif DEDUCAO["precisa_gpu"] == "sim":
            memoria["perfil"] = "notebook_gamer"


    elif DEDUCAO["formato"] == "desktop_ou_console":
        if DEDUCAO["precisa_gpu"] == "nao" and DEDUCAO["foco"] == "basico":
            memoria["perfil"] = "pc_basico"

        elif DEDUCAO["precisa_gpu"] == "nao" and DEDUCAO["produtividade"] == "produtividade":
            memoria["perfil"] = "pc_trabalho"

        elif DEDUCAO["precisa_gpu"] == "sim" and DEDUCAO["foco"] == "produtividade":
            memoria["perfil"] = "pc_gamer"

        elif DEDUCAO["precisa_gpu"] == "sim" and DEDUCAO["foco"] == "diversao":
            memoria["perfil"] = "console"



        


    
def regra_RECOMENDAÇÃO_FINAL(memoria): # RECOMENDAÇÃO FINAL (Perfil + Orçamento)
    
    RECOMENDAÇÃO_FINAL = memoria

    #notebook_basico
    if RECOMENDAÇÃO_FINAL["perfil"] == "notebook_basico":
        if RECOMENDAÇÃO_FINAL["orcamento"] == "baixo":
            memoria["resultado"] = "note_basico"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "medio":
            memoria["resultado"] = "note_medio"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "alto":
            memoria["resultado"] = "macbook"
    

    #notebook_trabalho
    elif RECOMENDAÇÃO_FINAL["perfil"] == "notebook_trabalho": 
        if RECOMENDAÇÃO_FINAL["orcamento"] == "baixo":
            memoria["resultado"] = "note_basico"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "medio":
            memoria["resultado"] = "note_medio"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "alto":
            memoria["resultado"] = "macbook"


    #notebook_gamer
    elif RECOMENDAÇÃO_FINAL["perfil"] == "notebook_gamer":
        if RECOMENDAÇÃO_FINAL["orcamento"] == "baixo":
            memoria["resultado"] = "nenhum"
            memoria["motivo"] = "Orçamento incompatível para notebook com placa de vídeo."

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "medio":
            memoria["resultado"] = "note_gamer"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "alto":
            memoria["resultado"] = "note_gamer"


    #pc_basico
    elif RECOMENDAÇÃO_FINAL["perfil"] == "pc_basico": 
        if RECOMENDAÇÃO_FINAL["orcamento"] == "baixo":
            memoria["resultado"] = "pc_basico"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "medio":
            memoria["resultado"] = "pc_trabalho"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "alto":
            memoria["resultado"] = "pc_trabalho"

    #pc trabalho
    elif RECOMENDAÇÃO_FINAL["perfil"] == "pc_trabalho": 
        if RECOMENDAÇÃO_FINAL["orcamento"] == "baixo":
            memoria["resultado"] = "pc_basico"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "medio":
            memoria["resultado"] = "pc_trabalho"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "alto":
            memoria["resultado"] = "pc_trabalho"

    #pc gamer
    elif RECOMENDAÇÃO_FINAL["perfil"] == "pc_gamer": 
        if RECOMENDAÇÃO_FINAL["orcamento"] == "baixo":
            memoria["resultado"] = "nenhum"
            memoria["motivo"] = "Orçamento insuficiente para montar um PC voltado para alta produtividade gráfica."

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "medio":
            memoria["resultado"] = "nenhum"
            memoria["motivo"] = "Orçamento insuficiente para um PC Gamer. Considere um Console."


        elif RECOMENDAÇÃO_FINAL["orcamento"] == "alto":
            memoria["resultado"] = "pc_gamer"

    #console
    elif RECOMENDAÇÃO_FINAL["perfil"] == "console": 
        if RECOMENDAÇÃO_FINAL["orcamento"] == "baixo":
            memoria["resultado"] = "xbox_s"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "medio":
            memoria["resultado"] = "xbox_x"

        elif RECOMENDAÇÃO_FINAL["orcamento"] == "alto":
            memoria["resultado"] = "pc_gamer"
            memoria["motivo"] = "Com seu orçamento alto, um PC Gamer oferece a mesma diversão do console, mas com mais versatilidade."







