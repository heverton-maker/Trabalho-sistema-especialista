import operator
from base_conhecimento import regras as REGRAS_PADRAO

OPERADORES = {
    "==": operator.eq,
    "!=": operator.ne,
    ">": operator.gt,
    ">=": operator.ge,
    "<": operator.lt,
    "<=": operator.le,
    "in": lambda valor, colecao: valor in colecao,
    "not in": lambda valor, colecao: valor not in colecao,
}


def avaliar_condicao(condicao, fatos):
    nome_fato, simbolo, valor_esperado = condicao
    if nome_fato not in fatos:
        return False
    comparar = OPERADORES.get(simbolo)
    if comparar is None:
        raise ValueError(f"Operador não suportado: '{simbolo}'")
    return comparar(fatos[nome_fato], valor_esperado)


def regra_satisfeita(condicoes, fatos):
    return all(avaliar_condicao(c, fatos) for c in condicoes)


def inferir_recomendacao(dados_cliente, base_regras=None):
    lista_regras = REGRAS_PADRAO if base_regras is None else base_regras
    fatos = dict(dados_cliente)
    origem = {chave: "entrada" for chave in dados_cliente}
    regras_ativadas = []
    regras_por_id = {}

    mudou = True
    while mudou:
        mudou = False
        for regra in lista_regras:
            regra_id = regra["id"]
            if regra_id in regras_ativadas:
                continue

            if regra_satisfeita(regra["se"], fatos):
                for chave, valor in regra["entao"].items():
                    fatos[chave] = valor
                    origem[chave] = regra_id
                regras_ativadas.append(regra_id)
                regras_por_id[regra_id] = regra
                mudou = True

    if "resultado" not in fatos:
        fatos["resultado"] = "nenhum"
        origem["resultado"] = "sistema"
        valor_dinheiro = fatos.get("dinheiro", 0)
        if valor_dinheiro < 1800:
            fatos["motivo"] = (
                "Orçamento abaixo do valor mínimo disponível no catálogo (R$ 1.800,00)."
            )
        elif valor_dinheiro > 99999.99:
            fatos["motivo"] = (
                "Orçamento acima do limite máximo configurado nas regras do sistema (R$ 99.999,99)."
            )
        else:
            fatos["motivo"] = (
                "Não foi possível concluir uma recomendação com as informações fornecidas."
            )
        origem["motivo"] = "sistema"

    return {
        "resultado": fatos["resultado"],
        "regras_ativadas": regras_ativadas,
        "regras_por_id": regras_por_id,
        "motivo": fatos.get("motivo"),
        "fatos": fatos,
        "origem": origem,
    }


