from __future__ import annotations

from typing import Dict, List

from .models import Assento, Cliente, Ingresso, ValorInvalidoError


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
