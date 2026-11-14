
def explicar_recomendacao(produto, regras_ativadas, produtos):
    if produto == "nenhum":
        return "Nenhum produto recomendado devido às limitações de orçamento."

    item = produtos[produto]

    explicacao = (
        f"Recomendamos o {item['nome']} "
        f"porque as regras ativadas foram: "
        f"{', '.join(regras_ativadas)}. "
        f"O produto atende ao perfil identificado "
        f"e possui preço de R$ {item['preco']}."
    )

    return explicacao

regras_ativadas = [
    "Orçamento baixo",
    "Uso para estudos",
    "Preferência por mobilidade"
]

resultado = explicar_recomendacao(
    "note_basico",
    regras_ativadas,
    produtos
)

print(resultado)
