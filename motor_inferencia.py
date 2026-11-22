
from base_conhecimento import regras


def regra_satisfeita(condicoes, fatos):
    for chave, valor in condicoes.items():
        if chave == "dinheiro_min":
            if fatos.get("dinheiro", 0) < valor:
                return False
        elif chave == "dinheiro_max":
            if fatos.get("dinheiro", 0) > valor:
                return False
        else:
            if fatos.get(chave) != valor:
                return False
    return True


def inferir_recomendacao(dados_cliente):
    fatos = dict(dados_cliente)
    regras_ativadas = []

    mudou = True
    while mudou:
        mudou = False
        for regra in regras:
            if regra["id"] in regras_ativadas:
                continue

            if regra_satisfeita(regra["SE"], fatos):
                fatos.update(regra["ENTAO"])
                regras_ativadas.append(regra["id"])
                mudou = True

    if "resultado" not in fatos:
        fatos["resultado"] = "nenhum"
        if fatos.get("dinheiro", 0) < 1800:
            fatos["motivo"] = (
                "Orçamento abaixo do valor mínimo disponível no catálogo (R$ 1.800,00)."
            )
        elif fatos.get("dinheiro", 0) > 99999.99:
            fatos["motivo"] = (
                "Orçamento acima do limite máximo configurado nas regras do sistema (R$ 99.999,99)."
            )
        else:
            fatos["motivo"] = (
                "Não foi possível concluir uma recomendação com as informações fornecidas."
            )

    return {
        "resultado": fatos["resultado"],
        "regras_ativadas": regras_ativadas,
        "motivo": fatos.get("motivo"),
        "fatos": fatos
    }



