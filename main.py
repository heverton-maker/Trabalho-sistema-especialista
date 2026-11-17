
def apresentar_sistema():
    print("\n" + "=" * 50)
    print("       SETUPIDEAL - RECOMENDADOR")
    print("=" * 50)
    print("Descubra qual eletrônico combina com suas necessidades.")
    print("Responda algumas perguntas para receber uma recomendação.")
    print("=" * 50)


def solicitar_texto(pergunta):
    while True:
        resposta = input(pergunta).strip()

        if resposta:
            return resposta

        print("Entrada inválida. Digite uma resposta.")


def solicitar_inteiro(pergunta):
    while True:
        try:
            valor = int(input(pergunta))

            if valor > 0:
                return valor

            print("Digite um valor maior que zero.")

        except ValueError:
            print("Digite apenas números inteiros.")


def solicitar_opcao(pergunta, opcoes):
    while True:
        print("\n" + pergunta)

        for numero, opcao in enumerate(opcoes, start=1):
            print(f"{numero}. {opcao[1]}")

        try:
            escolha = int(input("Escolha uma opção: "))

            if 1 <= escolha <= len(opcoes):
                return opcoes[escolha - 1][0]

            print("Opção inválida.")

        except ValueError:
            print("Digite apenas números.")


def coletar_dados_cliente():
    nome = solicitar_texto("\nDigite seu nome: ")

    dinheiro = solicitar_inteiro(
        "Quanto pretende investir? R$ "
    )

    mobilidade = solicitar_opcao(
        "Você precisa transportar o equipamento?",
        [
            ("mobile", "Sim, preciso de mobilidade"),
            ("fixo", "Não, pode ficar em local fixo")
        ]
    )

    uso = solicitar_opcao(
        "Qual será o principal uso?",
        [
            ("estudos", "Estudos"),
            ("trabalho", "Trabalho"),
            ("jogos", "Jogos"),
            ("hibrido", "Jogos e trabalho")
        ]
    )

    return {
        "nome": nome,
        "dinheiro": dinheiro,
        "mobilidade": mobilidade,
        "uso": uso
    }


def executar_sistema():
    apresentar_sistema()


if __name__ == "__main__":
    executar_sistema()
