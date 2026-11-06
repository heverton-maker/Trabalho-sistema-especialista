# Sistema Especialista: [Nome do Projeto]

## Descrição do Negócio
Este protótipo é um Sistema Especialista desenvolvido para a empresa XX [inserir segmento, ex: prestação de serviços de manutenção]. O objetivo do sistema é atuar na triagem e diagnóstico rápido, cruzando informações do cliente para apoiar a tomada de decisão de forma automatizada e justificada.

## Arquitetura e Implementação
O projeto foi estruturado seguindo os conceitos clássicos de Sistemas Especialistas abordados na disciplina, separando o conhecimento do motor lógico:

* **Base de Conhecimento:** Arquivo isolado contendo XX regras de produção no formato `SE <condição> ENTÃO <conclusão>`, além da base de fatos do domínio.
* **Motor de Inferência:** Desenvolvido em Python. O algoritmo utiliza a estratégia de **encadeamento para frente (forward chaining)**, partindo dos fatos informados pelo usuário na Memória de Trabalho para explorar todas as conclusões possíveis.
* **Módulo de Explicação:** O sistema conta com rastreabilidade, sendo capaz de justificar suas conclusões informando quais regras e fatos basearam a decisão (módulo "Por que / Como").
* **Tratamento de Exceções:** Implementação de tratativas para entradas inválidas e para cenários onde não é possível chegar a uma conclusão com os dados fornecidos.

## Como Executar
1. Clone este repositório.
2. Certifique-se de ter o Python instalado.
3. Execute o arquivo `main.py` no terminal.
4. Siga as instruções e responda às perguntas apresentadas no console.

## Equipe
* Herverton
* Nicolas
* Pedro
* Rodrigo