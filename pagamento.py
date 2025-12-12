
from abc import ABC, abstractmethod

class Pagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, valor: float) -> None:
        pass


class CartaoCredito(Pagamento):
    def __init__(self, numero_cartao: str, nome_titular: str, validade: str, cvv: str):
        self.numero_cartao = numero_cartao
        self.nome_titular = nome_titular
        self.validade = validade
        self.cvv = cvv

    def processar_pagamento(self, valor: float) -> None:
        print(f"€{valor:.2f} com Cartão de Crédito (", self.numero_cartao, ")")


class PayPal(Pagamento):
    def __init__(self, email: str):
        self.email = email

    def processar_pagamento(self, valor: float) -> None:
        print(f"€{valor:.2f} com PayPal (email:", self.email, ")")


class TransferenciaBancaria(Pagamento):
    def __init__(self, conta: str, agencia: str, banco: str):
        self.conta = conta
        self.agencia = agencia
        self.banco = banco


    def processar_pagamento(self, valor: float) -> None:
        print(f"€{valor:.2f} com Transferência Bancária (banco:", self.banco, ", conta:", self.conta, ")")



def realizar_pagamento(metodo: Pagamento, valor: float) -> None:
    """

    """
    metodo.processar_pagamento(valor)


cartao_credito = CartaoCredito("12345678", "João Silva", "12/25", "123")
paypal = PayPal(email = "joao.silva@email.com")
transferencia = TransferenciaBancaria(banco="Banco Central", agencia ="1234", conta="12345678")

realizar_pagamento(cartao_credito,150.00)
realizar_pagamento(paypal, 200.00)
realizar_pagamento(transferencia, 300.00)