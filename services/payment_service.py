class PaymentService:
    def __init__(self, order_service):
        self.order_service = order_service

    def process_payment(self, order, payment_strategy, value):
        if value < order.total:
            print("Valor insuficiente!")
            return False
        success = payment_strategy.pay(order, value)
        if success:
            self.order_service.update_status(order.id, "aprovado")
        return success
