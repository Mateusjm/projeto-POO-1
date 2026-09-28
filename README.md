# projeto-POO-1
from abc import ABC, abstractmethod

# =====================================================================
# 1. CLASSES DE DOMÍNIO (ASSENTOS) - HERANÇA E POLIMORFISMO
# =====================================================================

class Assento(ABC):
    """Classe Abstrata que representa um assento genérico no cinema."""
    def __init__(self, numero: str, preco_base: float):
        self._numero = numero
        self._preco_base = preco_base
        self._ocupado = False  # Encapsulamento: o estado começa sempre livre

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def ocupado(self) -> bool:
        return self._ocupado

    @ocupado.setter
    def ocupado(self, status: bool):
        self._ocupado = status

    @abstractmethod
    def calcular_preco(self) -> float:
        """Método abstrato modificado por Polimorfismo nas subclasses."""
        pass


class AssentoComum(Assento):
    """Subclasse para assentos padrão do cinema."""
    def calcular_preco(self) -> float:
        # O assento comum cobra exatamente o preço base da sessão
        return self._preco_base


class AssentoVIP(Assento):
    """Subclasse para assentos VIP (reclináveis e com mais espaço)."""
    def calcular_preco(self) -> float:
        # Polimorfismo: O assento VIP possui um acréscimo de 50% no valor
        return self._preco_base * 1.50


# =====================================================================
# 2. GESTÃO DE VENDAS E CLIENTES
# =====================================================================

class Cliente:
    """Representa o comprador do ingresso."""
    def __init__(self, nome: str, possui_meia_entrada: bool):
        self.nome = nome
        self.possui_meia_entrada = possui_meia_entrada


class Ingresso:
    """Associa um Cliente a um Assento e calcula o valor final da venda."""
    def __init__(self, cliente: Cliente, assento: Assento):
        self.cliente = cliente
        self.assento = assento
        # Modifica o estado do assento de forma segura usando o setter
        self.assento.ocupado = True 

    def calcular_valor_final(self) -> float:
        preco_assento = self.assento.calcular_preco()
        # Se o cliente tiver direito a meia-entrada, paga metade do valor do assento
        if self.cliente.possui_meia_entrada:
            return preco_assento * 0.5
        return preco_assento

    def exibir_recibo(self):
        tipo_assento = "VIP ⭐" if isinstance(self.assento, AssentoVIP) else "Comum 🎬"
        print(f"🎟️ Ingresso [Assento {self.assento.numero} - {tipo_assento}]")
        print(f"   Cliente: {self.cliente.nome}")
        print(f"   Valor Pago: R$ {self.calcular_valor_final():.2f}")
        print("-" * 45)


# =====================================================================
# 3. SIMULAÇÃO PRÁTICA (EXECUÇÃO)
# =====================================================================
if __name__ == "__main__":
    print("=" * 45)
    print("      CINE-LOCAL: RESERVA DE INGRESSOS       ")
    print("=" * 45)

    # Criando os assentos da sala (Preço base da sessão: R$ 30,00)
    cadeira_A1 = AssentoComum(numero="A1", preco_base=30.0)
    cadeira_VIP = AssentoVIP(numero="VIP-01", preco_base=30.0)

    # Criando os clientes
    cliente1 = Cliente(nome="Lucas (Estudante)", possui_meia_entrada=True)
    cliente2 = Cliente(nome="Ana Maria", possui_meia_entrada=False)

    vendas = []

    # Cenário 1: Lucas compra a Cadeira Comum A1 (Gera meia-entrada sobre o valor comum)
    if not cadeira_A1.ocupado:
        vendas.append(Ingresso(cliente=cliente1, assento=cadeira_A1))

    # Cenário 2: Tentativa de comprar a mesma cadeira A1 (O sistema vai bloquear)
    if cadeira_A1.ocupado:
        print(f"❌ Erro: O assento {cadeira_A1.numero} já está ocupado!")

    # Cenário 3: Ana compra o Assento VIP (Paga valor VIP cheio)
    if not  cadeira_VIP.ocupado:
        vendas.append(Ingresso(cliente=cliente2, assento=cadeira_VIP))

    print("\n================ RECIBOS EMITIDOS ================")
    for ingresso in vendas:
        ingresso.exibir_recibo()
