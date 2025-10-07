from models.order_item import OrderItem
from models.order import Order
from repositories.order_repository import OrderRepository
from services.order_service import OrderService
from services.payment_service import PaymentService
from services.notification_service import NotificationService
from strategies.payment_strategy import CardPayment, PixPayment, BoletoPayment
from strategies.discount_strategy import NormalDiscount, TenPercentDiscount, TwentyPercentDiscount, VipDiscount

def main():
    repo = OrderRepository()
    notifier = NotificationService()
    order_service = OrderService(repo, notifier)
    payment_service = PaymentService(order_service)

    # Pedido 1
    items1 = [
        OrderItem("produto1", 100, 2, NormalDiscount()),
        OrderItem("produto2", 50, 1, TenPercentDiscount())
    ]
    order1 = Order("João Silva", items1, customer_type="normal")
    order_service.create_order(order1)
    payment_service.process_payment(order1, CardPayment(), 250)
    order_service.update_status(order1.id, "enviado")
    order_service.update_status(order1.id, "entregue")

    # Pedido 2
    items2 = [
        OrderItem("produto3", 200, 1, TwentyPercentDiscount())
    ]
    order2 = Order("Maria Santos", items2, customer_type="vip", discount=VipDiscount())
    order_service.create_order(order2)
    payment_service.process_payment(order2, PixPayment(), 160)

    # Relatórios
    order_service.generate_report("vendas")
    order_service.generate_report("clientes")

if __name__ == "__main__":
    main()
