def mostrar_arvore(fato, fatos, origem, regras_por_id, nivel=0):
    prefixo = "  " * nivel + ("|-- " if nivel > 0 else "")
    valor = fatos.get(fato, "não informado")
    fonte = origem.get(fato)

    if fonte == "entrada" or fonte is None:
        return [f"{prefixo}{fato} = {valor} (usuário)"]

    if fonte == "sistema":
        return [f"{prefixo}{fato} = {valor} (sistema)"]

    linhas = [f"{prefixo}{fato} = {valor} [{fonte}]"]
    regra = regras_por_id.get(fonte, {})

    usados = set()
    for cond in regra.get("se", []):
        nome_cond = cond[0]
        if nome_cond not in usados:
            usados.add(nome_cond)
            linhas.extend(
                mostrar_arvore(nome_cond, fatos, origem, regras_por_id, nivel + 1)
            )

    return linhas


def explicar_recomendacao(dados, resultado, produto=None):
    id_prod = resultado.get("resultado")
    regras = resultado.get("regras_ativadas", [])
    fatos = resultado.get("fatos", dados)
    origem = resultado.get("origem", {})
    regras_por_id = resultado.get("regras_por_id", {})
    motivo = resultado.get("motivo")

    resumo = (
        f"Orçamento: R$ {dados['dinheiro']:.2f} | "
        f"Mobilidade: {dados['mobilidade']} | "
        f"Uso: {dados['uso']}"
    )
    trilha = " -> ".join(regras) if regras else "Nenhuma regra ativada"

    arvore = ""
    if "resultado" in origem:
        linhas = mostrar_arvore("resultado", fatos, origem, regras_por_id)
        arvore = "Árvore de decisão:\n" + "\n".join(linhas) + "\n"

    if id_prod == "nenhum" or produto is None:
        detalhe = motivo if motivo else "Nenhuma opção atendeu aos critérios."
        return (
            f"Dados informados: {resumo}\n"
            f"{arvore}"
            f"Regras ativadas: {trilha}\n"
            f"Resultado: Sem recomendação. {detalhe}"
        )

    texto = (
        f"Dados informados: {resumo}\n"
        f"{arvore}"
        f"Regras ativadas: {trilha}\n"
        f"Resultado: {produto['nome']} ({produto['categoria']}) — "
        f"R$ {produto['preco']:.2f} (foco em {produto['foco']})."
    )

    if motivo:
        texto += f"\nObs.: {motivo}"

    return texto
