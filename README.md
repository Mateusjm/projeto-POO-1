from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, List


# =====================================================================
# EXCEÇÕES DE DOMÍNIO
# =====================================================================

class ErroReserva(Exception):
    """Exceção base para erros relacionados a assentos e ingressos."""


class AssentoIndisponivelError(ErroReserva):
    """Lançada quando há tentativa de reservar um assento já ocupado."""


class ValorInvalidoError(ErroReserva):
    """Lançada quando valores financeiros ou dados de entrada são inválidos."""


# =====================================================================
# 1. CLASSES DE DOMÍNIO (ASSENTOS) - HERANÇA, ENCAPSULAMENTO E POLIMORFISMO
# =====================================================================

class Assento(ABC):
    """Classe abstrata que representa um assento genérico no cinema."""

    def __init__(self, numero: str, preco_base: float):
        if not numero or not numero.strip():
            raise ValueError("O número do assento não pode ser vazio.")
        if preco_base <= 0:
            raise ValorInvalidoError("O preço base do assento deve ser maior que zero.")

        self._numero = numero.strip().upper()
        self._preco_base = float(preco_base)
        self._ocupado = False

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def preco_base(self) -> float:
        return self._preco_base

    @property
    def ocupado(self) -> bool:
        return self._ocupado

    def reservar(self) -> None:
        """Marca o assento como ocupado caso esteja livre."""
        if self._ocupado:
            raise AssentoIndisponivelError(f"O assento {self._numero} já está ocupado.")
        self._ocupado = True

    def liberar(self) -> None:
        """Libera o assento para novas reservas."""
        self._ocupado = False

    @abstractmethod
    def tipo_descricao(self) -> str:
        """Retorna o nome amigável do tipo de assento."""

    @abstractmethod
    def calcular_preco(self) -> float:
        """Método abstrato sobrescrito por polimorfismo nas subclasses."""


class AssentoComum(Assento):
    """Assento padrão do cinema (cobra 100% do preço base)."""

    def tipo_descricao(self) -> str:
        return "Comum"

    def calcular_preco(self) -> float:
        return round(self._preco_base, 2)


class AssentoVIP(Assento):
    """Assento VIP reclinável com acréscimo de 50% sobre o preço base."""

    ACRESCIMO_VIP = 1.50

    def tipo_descricao(self) -> str:
        return "VIP"

    def calcular_preco(self) -> float:
        return round(self._preco_base * self.ACRESCIMO_VIP, 2)


class AssentoDBox(Assento):
    """Assento com movimento sincronizado ao filme (acréscimo de 80%)."""

    ACRESCIMO_DBOX = 1.80

    def tipo_descricao(self) -> str:
        return "D-Box"

    def calcular_preco(self) -> float:
        return round(self._preco_base * self.ACRESCIMO_DBOX, 2)


# =====================================================================
# 2. CLIENTE, INGRESSO E SESSÃO
# =====================================================================

class Cliente:
    """Representa um cliente que adquire ingressos."""

    def __init__(self, nome: str, possui_meia_entrada: bool = False):
        if not nome or not nome.strip():
            raise ValueError("O nome do cliente não pode ser vazio.")
        self._nome = nome.strip()
        self._possui_meia_entrada = bool(possui_meia_entrada)

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def possui_meia_entrada(self) -> bool:
        return self._possui_meia_entrada

    def __str__(self) -> str:
        tipo = "Meia-entrada" if self._possui_meia_entrada else "Inteira"
        return f"{self._nome} ({tipo})"


class Ingresso:
    """Associa um Cliente a um Assento reservado e calcula o valor final."""

    DESCONTO_MEIA = 0.50

    def __init__(self, cliente: Cliente, assento: Assento):
        assento.reservar()  # Garante atomicidade: só cria ingresso se o assento estiver livre
        self._cliente = cliente
        self._assento = assento
        self._data_emissao = datetime.now()

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def assento(self) -> Assento:
        return self._assento

    @property
    def data_emissao(self) -> datetime:
        return self._data_emissao

    def calcular_valor_final(self) -> float:
        valor = self._assento.calcular_preco()
        if self._cliente.possui_meia_entrada:
            valor *= self.DESCONTO_MEIA
        return round(valor, 2)

    def formatar_recibo(self) -> str:
        modalidade = "Meia-entrada (50%)" if self._cliente.possui_meia_entrada else "Inteira"
        return (
            f"Ingresso [Assento {self._assento.numero} - {self._assento.tipo_descricao()}]\n"
            f"  Cliente: {self._cliente.nome} ({modalidade})\n"
            f"  Emitido em: {self._data_emissao.strftime('%d/%m/%Y %H:%M')}\n"
            f"  Valor Pago: R$ {self.calcular_valor_final():.2f}"
        )


class SessaoCinema:
    """Gerencia os assentos de uma sessão e o registro de ingressos vendidos."""

    def __init__(self, filme: str, horario: str, preco_base: float):
        if not filme or not filme.strip():
            raise ValueError("O nome do filme não pode ser vazio.")
        if preco_base <= 0:
            raise ValorInvalidoError("O preço base da sessão deve ser maior que zero.")

        self.filme = filme.strip()
        self.horario = horario.strip()
        self.preco_base = float(preco_base)
        self._assentos: Dict[str, Assento] = {}
        self._ingressos: List[Ingresso] = []

    def adicionar_assento(self, assento: Assento) -> None:
        if assento.numero in self._assentos:
            raise ValueError(f"Já existe um assento cadastrado com o código {assento.numero}.")
        self._assentos[assento.numero] = assento

    def assentos_disponiveis(self) -> List[Assento]:
        return [a for a in self._assentos.values() if not a.ocupado]

    def vender_ingresso(self, cliente: Cliente, numero_assento: str) -> Ingresso:
        codigo = numero_assento.strip().upper()
        if codigo not in self._assentos:
            raise KeyError(f"Assento {codigo} não encontrado nesta sessão.")

        assento = self._assentos[codigo]
        ingresso = Ingresso(cliente=cliente, assento=assento)
        self._ingressos.append(ingresso)
        return ingresso

    def cancelar_ingresso(self, numero_assento: str) -> None:
        codigo = numero_assento.strip().upper()
        for idx, ingresso in enumerate(self._ingressos):
            if ingresso.assento.numero == codigo:
                ingresso.assento.liberar()
                self._ingressos.pop(idx)
                return
        raise KeyError(f"Não há ingresso ativo para o assento {codigo}.")

    def faturamento_total(self) -> float:
        return round(sum(i.calcular_valor_final() for i in self._ingressos), 2)

    def resumo_sessao(self) -> str:
        total_assentos = len(self._assentos)
        ocupados = sum(1 for a in self._assentos.values() if a.ocupado)
        livres = total_assentos - ocupados
        return (
            f"Filme: {self.filme} | Horário: {self.horario}\n"
            f"Assentos: {ocupados} ocupados / {livres} livres (Total: {total_assentos})\n"
            f"Faturamento atual: R$ {self.faturamento_total():.2f}"
        )


# =====================================================================
# 3. SIMULAÇÃO PRÁTICA
# =====================================================================

if __name__ == "__main__":
    print("=" * 52)
    print("        CINE-LOCAL: SISTEMA DE SESSÕES E INGRESSOS")
    print("=" * 52)

    sessao = SessaoCinema(filme="Interestelar", horario="19:30", preco_base=30.0)

    # Cadastro de assentos da sala
    sessao.adicionar_assento(AssentoComum("A1", sessao.preco_base))
    sessao.adicionar_assento(AssentoComum("A2", sessao.preco_base))
    sessao.adicionar_assento(AssentoVIP("VIP-01", sessao.preco_base))
    sessao.adicionar_assento(AssentoDBox("DBOX-01", sessao.preco_base))

    cliente1 = Cliente("Lucas", possui_meia_entrada=True)
    cliente2 = Cliente("Ana Maria", possui_meia_entrada=False)
    cliente3 = Cliente("Carlos", possui_meia_entrada=True)

    # Cenário 1: Venda comum + meia-entrada (R$ 30,00 * 0,5 = R$ 15,00)
    try:
        ing1 = sessao.vender_ingresso(cliente1, "A1")
        print("Venda realizada com sucesso para A1.")
    except ErroReserva as exc:
        print(f"Erro: {exc}")

    # Cenário 2: Tentativa de vender assento já ocupado (bloqueado com exceção)
    try:
        sessao.vender_ingresso(cliente2, "A1")
    except ErroReserva as exc:
        print(f"Bloqueio esperado: {exc}")

    # Cenário 3: Venda VIP inteira (R$ 30,00 * 1,5 = R$ 45,00)
    try:
        ing2 = sessao.vender_ingresso(cliente2, "VIP-01")
        print("Venda realizada com sucesso para VIP-01.")
    except ErroReserva as exc:
        print(f"Erro: {exc}")

    # Cenário 4: Venda D-Box meia-entrada (R$ 30,00 * 1,8 * 0,5 = R$ 27,00)
    try:
        ing3 = sessao.vender_ingresso(cliente3, "DBOX-01")
        print("Venda realizada com sucesso para DBOX-01.")
    except ErroReserva as exc:
        print(f"Erro: {exc}")

    print("\n================ RECIBOS EMITIDOS ================")
    for ingresso in [ing1, ing2, ing3]:
        print(ingresso.formatar_recibo())
        print("-" * 52)

    print("\n================ RESUMO DA SESSÃO ================")
    print(sessao.resumo_sessao())
    print("Assentos ainda livres:", [a.numero for a in sessao.assentos_disponiveis()])

