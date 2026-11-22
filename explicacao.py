def explicar_recomendacao(dados_cliente, resultado_motor, produto=None):
    identificador = resultado_motor.get("resultado")
    regras_ativadas = resultado_motor.get("regras_ativadas", [])
    motivo = resultado_motor.get("motivo")

    fatos_texto = (
        f"Orçamento: R$ {dados_cliente['dinheiro']:.2f} | "
        f"Mobilidade: {dados_cliente['mobilidade']} | "
        f"Uso: {dados_cliente['uso']}"
    )

    regras_texto = " -> ".join(regras_ativadas) if regras_ativadas else "Nenhuma regra registrada"

    if identificador == "nenhum" or produto is None:
        justificativa = motivo if motivo else "Restrições de orçamento ou perfil incompatível."
        return (
            f"Fatos analisados: {fatos_texto}\n"
            f"Caminho de inferência: {regras_texto}\n"
            f"Conclusão: Nenhum produto recomendado. {justificativa}"
        )

    explicacao = (
        f"Fatos analisados: {fatos_texto}\n"
        f"Caminho de inferência: {regras_texto}\n"
        f"Conclusão: Recomendamos o {produto['nome']} ({produto['categoria']}) "
        f"pois atende ao foco '{produto['foco']}' dentro da sua faixa de investimento "
        f"(R$ {produto['preco']:.2f})."
    )

    if motivo:
        explicacao += f"\nJustificativa adicional: {motivo}"

    return explicacao
