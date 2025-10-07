from models.order import Order

class OrderService:
    def __init__(self, repository, notifier):
        self.repository = repository
        self.notifier = notifier

    def create_order(self, order: Order):
        self.repository.save(order)
        self.notifier.notify(order.customer_name, "Pedido recebido!")

    def update_status(self, order_id, status):
        order = self.repository.get_by_id(order_id)
        if not order:
            return
        self.repository.update_status(order_id, status)
        self.notifier.notify(order[1], f"Pedido {status}!")

    def generate_report(self, report_type):
        if report_type == "vendas":
            orders = self.repository.list_all()
            total = sum(o[3] for o in orders)
            print("=== RELATÓRIO DE VENDAS ===")
            for o in orders:
                print(f"Pedido #{o[0]} - Cliente: {o[1]} - Total: R${o[3]:.2f} - Status: {o[4]}")
            print(f"Total Geral: R${total:.2f}")
        elif report_type == "clientes":
            customers = self.repository.list_customers()
            print("=== RELATÓRIO DE CLIENTES ===")
            for c in customers:
                print(f"Cliente: {c[0]} ({c[1]})")
