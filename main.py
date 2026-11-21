from base_conhecimento import produtos
from motor_inferencia import inferir_recomendacao

try:
    from explicacao import explicar_recomendacao
    MODULO_EXPLICACAO = True
except ImportError:
    MODULO_EXPLICACAO = False


def apresentar_sistema():
    print("\n" + "=" * 50)
    print("          SETUPIDEAL - RECOMENDADOR")
    print("  Varejo de Eletrônicos | Sistema Especialista")
    print("=" * 50)
    print("Apoio à decisão de compra: descubra qual equipamento")
    print("melhor atende ao seu perfil e orçamento.")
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
            print("Entrada inválida. Digite apenas números inteiros.")


def solicitar_opcao(pergunta, opcoes):
    while True:
        print("\n" + pergunta)

        for numero, opcao in enumerate(opcoes, start=1):
            print(f"{numero}. {opcao[1]}")

        try:
            escolha = int(input("Escolha uma opção: "))

            if 1 <= escolha <= len(opcoes):
                return opcoes[escolha - 1][0]

            print("Opção inválida. Escolha um número da lista.")

        except ValueError:
            print("Entrada inválida. Digite apenas números.")


def coletar_dados_cliente():
    nome = solicitar_texto("\nDigite seu nome: ")

    dinheiro = solicitar_inteiro(
        "Quanto pretende investir no eletrônico? R$ "
    )

    mobilidade = solicitar_opcao(
        "Você precisa transportar o equipamento?",
        [
            ("mobile", "Sim, preciso de mobilidade"),
            ("fixo", "Não, pode ficar em um local fixo")
        ]
    )

    uso = solicitar_opcao(
        "Qual será o principal uso do equipamento?",
        [
            ("estudos", "Estudos e atividades básicas"),
            ("trabalho", "Trabalho e produtividade"),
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


def exibir_perfil(dados_cliente):
    print("\n" + "=" * 50)
    print("             RESUMO DO PERFIL")
    print("=" * 50)

    print(f"Nome: {dados_cliente['nome']}")
    print(f"Orçamento: R$ {dados_cliente['dinheiro']:.2f}")
    print(f"Mobilidade: {dados_cliente['mobilidade']}")
    print(f"Uso principal: {dados_cliente['uso']}")

    print("=" * 50)


def exibir_recomendacao(dados_cliente, resultado_motor):
    identificador = resultado_motor.get("resultado")
    regras_ativadas = resultado_motor.get("regras_ativadas", [])
    motivo = resultado_motor.get("motivo")

    print("\n" + "=" * 50)
    print("              RESULTADO")
    print("=" * 50)

    if identificador == "nenhum" or identificador not in produtos:
        print("Não foi possível encontrar uma recomendação adequada.")

        if motivo:
            print(f"Motivo: {motivo}")

        print("\nRegras ativadas:")
        if regras_ativadas:
            for regra in regras_ativadas:
                print(f"- {regra}")
        else:
            print("Nenhuma regra informada pelo motor.")

    else:
        produto = produtos[identificador]

        print(f"Cliente: {dados_cliente['nome']}")
        print(f"Produto recomendado: {produto['nome']}")
        print(f"Categoria: {produto['categoria']}")
        print(f"Preço: R$ {produto['preco']:.2f}")
        print(f"Foco: {produto['foco']}")
        print(f"Placa de vídeo: {produto['gpu']}")
        print(f"Portabilidade: {produto['portabilidade']}")

        if motivo:
            print(f"Observação: {motivo}")

        print("\nRegras ativadas:")

        if regras_ativadas:
            for regra in regras_ativadas:
                print(f"- {regra}")
        else:
            print("Nenhuma regra informada pelo motor.")

        if MODULO_EXPLICACAO:
            explicacao = explicar_recomendacao(
                dados_cliente,
                resultado_motor,
                produto
            )

            if explicacao:
                print("\nExplicação da recomendação:")
                print(explicacao)

    print("=" * 50)


def processar_recomendacao(dados_cliente):
    try:
        resultado_motor = inferir_recomendacao(dados_cliente)

        if not isinstance(resultado_motor, dict):
            print("Erro: o motor de inferência retornou um resultado inválido.")
            return

        exibir_recomendacao(dados_cliente, resultado_motor)

    except Exception as erro:
        print("\nOcorreu um erro ao processar a recomendação.")
        print(f"Detalhes: {erro}")


def executar_sistema():
    apresentar_sistema()

    while True:
        dados_cliente = coletar_dados_cliente()

        exibir_perfil(dados_cliente)

        confirmar = solicitar_opcao(
            "As informações estão corretas?",
            [
                ("sim", "Sim, continuar"),
                ("nao", "Não, preencher novamente")
            ]
        )

        if confirmar == "nao":
            print("\nVamos preencher os dados novamente.")
            continue

        processar_recomendacao(dados_cliente)

        continuar = solicitar_opcao(
            "\nDeseja realizar outra recomendação?",
            [
                ("sim", "Sim"),
                ("nao", "Não")
            ]
        )

        if continuar == "nao":
            print("\nObrigado por utilizar o SetupIdeal!")
            break


if __name__ == "__main__":
    executar_sistema()