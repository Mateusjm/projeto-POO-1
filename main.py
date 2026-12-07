from src import (
    AssentoComum,
    AssentoDBox,
    AssentoVIP,
    Cliente,
    ErroReserva,
    SessaoCinema,
)


def executar_simulacao() -> None:
    print("=" * 52)
    print("        CINE-LOCAL: SISTEMA DE SESSÕES E INGRESSOS")
    print("=" * 52)

    sessao = SessaoCinema(filme="Interestelar", horario="19:30", preco_base=30.0)

    sessao.adicionar_assento(AssentoComum("A1", sessao.preco_base))
    sessao.adicionar_assento(AssentoComum("A2", sessao.preco_base))
    sessao.adicionar_assento(AssentoVIP("VIP-01", sessao.preco_base))
    sessao.adicionar_assento(AssentoDBox("DBOX-01", sessao.preco_base))

    cliente1 = Cliente("Lucas", possui_meia_entrada=True)
    cliente2 = Cliente("Ana Maria", possui_meia_entrada=False)
    cliente3 = Cliente("Carlos", possui_meia_entrada=True)

    ingressos_emitidos = []

    for cliente, assento_cod in [
        (cliente1, "A1"),
        (cliente2, "A1"),  # Tentativa intencional em assento já ocupado
        (cliente2, "VIP-01"),
        (cliente3, "DBOX-01"),
    ]:
        try:
            ingresso = sessao.vender_ingresso(cliente, assento_cod)
            ingressos_emitidos.append(ingresso)
            print(f"Venda realizada: {cliente.nome} -> {assento_cod}")
        except ErroReserva as exc:
            print(f"Bloqueio de reserva ({assento_cod}): {exc}")

    print("\n================ RECIBOS EMITIDOS ================")
    for ingresso in ingressos_emitidos:
        print(ingresso.formatar_recibo())
        print("-" * 52)

    print("\n================ RESUMO DA SESSÃO ================")
    print(sessao.resumo_sessao())
    print("Assentos ainda livres:", [a.numero for a in sessao.assentos_disponiveis()])


if __name__ == "__main__":
    executar_simulacao()
