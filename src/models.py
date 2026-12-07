from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime


class ErroReserva(Exception):
    """Exceção base para erros relacionados a assentos e ingressos."""


class AssentoIndisponivelError(ErroReserva):
    """Lançada quando há tentativa de reservar um assento já ocupado."""


class ValorInvalidoError(ErroReserva):
    """Lançada quando valores financeiros ou dados de entrada são inválidos."""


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
        assento.reservar()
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
