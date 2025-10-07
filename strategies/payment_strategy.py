class PaymentStrategy:
    def pay(self, order, value):
        raise NotImplementedError

class CardPayment(PaymentStrategy):
    def pay(self, order, value):
        print("Processando pagamento com cartão...")
        print("Cartão validado!")
        return True

class PixPayment(PaymentStrategy):
    def pay(self, order, value):
        print("Gerando QR Code PIX...")
        print("PIX recebido!")
        return True

class BoletoPayment(PaymentStrategy):
    def pay(self, order, value):
        print("Gerando boleto...")
        print("Boleto gerado!")
        return True
