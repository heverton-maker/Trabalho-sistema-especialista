# Sistema Especialista: SetupIdeal

## Descrição do Negócio
Este protótipo é um Sistema Especialista desenvolvido para apoiar a recomendação de setups de hardware (computadores, notebooks e consoles) com base no perfil e nas necessidades do usuário. O sistema cruza orçamento disponível, mobilidade e finalidade de uso para sugerir a opção mais adequada de forma automatizada e justificada, além de informar o motivo quando não há recomendação compatível.

## Arquitetura e Implementação
O projeto foi estruturado seguindo os conceitos clássicos de Sistemas Especialistas abordados na disciplina, separando a base de conhecimento do motor lógico e das interfaces de apoio:

- **Base de Conhecimento (`base_conhecimento.json` e `base_conhecimento.py`):** Base de conhecimento em formato JSON carregada e estruturada em Python, contendo 37 regras de produção encadeadas no formato `SE <condição> ENTÃO <conclusão>` (com operadores como `>=`, `<=` e `==`) e o catálogo de produtos/fatos do domínio.
- **Motor de Inferência (`motor_inferencia.py`):** Desenvolvido em Python utilizando **encadeamento para frente (*forward chaining*)**, partindo dos fatos informados pelo usuário na Memória de Trabalho, registrando a origem dos fatos e as regras ativadas, e validando restrições de orçamento (incluindo o piso mínimo de R$ 1.800,00 e casos sem recomendação).
- **Módulo de Explicação (`explicacao.py`):** Registra o rastreamento da inferência e apresenta justificativas das decisões e regras acionadas durante a execução.
- **Tratamento de Exceções:** Validação de entradas e retorno estruturado (`"nenhum"` com motivo detalhado) para cenários fora das faixas de orçamento ou sem configuração compatível.
- **Testes Unitários (`testes.py`):** Suíte automatizada com o módulo `unittest` cobrindo carregamento da base, recomendações válidas, regras ativadas, limites de orçamento e cenários `"nenhum"`.

## Como Executar

### Executar o sistema
1. Clone este repositório (os arquivos do projeto ficam em `Trabalho-sistema-especialista`).
2. Certifique-se de ter o Python 3 instalado.
3. Abra o terminal na pasta do projeto e execute: `python main.py`
4. Responda às perguntas exibidas no terminal para receber a recomendação e a justificativa.

### Executar os testes unitários
No terminal, dentro da pasta do projeto, execute: `python -m unittest testes.py -v`

## Equipe
- Herverton Ribeiro Damasio
- NICOLAS DA ROCHA RIOS MOREIRA
- PEDRO BHAKTI DOS SANTOS FEIJÓ
- RODRIGO SANT'ANA ARAGÃO