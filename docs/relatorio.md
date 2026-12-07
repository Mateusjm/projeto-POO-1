# Relatório Técnico — Projeto Computacional 1

## Título
Cine-Local: Sistema Orientado a Objetos para Controle de Sessões, Assentos e Emissão de Ingressos

## Descrição
O sistema modela o fluxo de venda e cancelamento de ingressos para sessões de cinema. Permite cadastrar assentos de diferentes categorias, registrar clientes com ou sem direito a meia-entrada, impedir reservas duplicadas no mesmo assento, emitir recibos e acompanhar a ocupação e o faturamento da sessão.

## Justificativa
Em operações de bilheteria e reservas, falhas de concorrência ou validações ausentes podem causar dupla venda de um mesmo assento ou erros no cálculo de tarifas diferenciadas (como categorias especiais de poltronas e meia-entrada). Aplicar Programação Orientada a Objetos centraliza essas regras em entidades bem definidas, reduzindo duplicação de código e facilitando a manutenção e expansão do sistema.

## Funcionalidades
- Cadastro de assentos **Comum**, **VIP** e **D-Box** vinculados a uma sessão.
- Bloqueio automático de reservas em assentos já ocupados por meio de exceções específicas (`AssentoIndisponivelError`).
- Cálculo automático do valor final considerando o tipo do assento e a condição de meia-entrada do cliente.
- Emissão de recibo formatado com data/hora, cliente, assento e valor pago.
- Cancelamento de ingresso com liberação do assento e recálculo do faturamento.
- Consulta de assentos disponíveis, resumo da sessão e faturamento total.

## Temas Abordados
- **Abstração:** classe base abstrata `Assento` definindo o contrato de precificação e descrição.
- **Herança:** especialização de `Assento` em `AssentoComum`, `AssentoVIP` e `AssentoDBox`.
- **Polimorfismo:** sobrescrita de `calcular_preco()` e `tipo_descricao()` conforme o tipo de poltrona.
- **Encapsulamento:** atributos internos (`_numero`, `_preco_base`, `_ocupado`, `_assentos`, `_ingressos`) expostos com controle via `@property` e métodos de estado (`reservar()`, `liberar()`).
- **Associação e Agregação:** `Ingresso` associa `Cliente` e `Assento`; `SessaoCinema` agrega coleções de assentos e ingressos.
- **Tratamento de Exceções:** criação de `ErroReserva`, `AssentoIndisponivelError` e `ValorInvalidoError`.

## Tecnologias
- **Python 3** (tipagem estática gradual, classes, propriedades e testes automatizados).
- **Git / GitHub** para versionamento e organização do repositório.

## Bibliotecas
- **Biblioteca padrão do Python:** `abc` (`ABC`, `abstractmethod`), `datetime` (`datetime`), `typing` (`Dict`, `List`) e `unittest` (testes unitários).

## Atribuição das Tarefas
- **Membro 1:** [Preencher nome] — Modelagem das classes de domínio (`src/models.py`) e regras de precificação/exceções.
- **Membro 2:** [Preencher nome] — Gestão de sessão, faturamento (`src/cinema.py`) e script principal (`main.py`).
- **Membro 3:** [Preencher nome] — Testes unitários (`tests/test_cinema.py`), diagrama de classes e redação do relatório (`docs/relatorio.md`).
