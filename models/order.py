from datetime import datetime

class Order:
    _id_counter = 1

    def __init__(self, customer_name, items, customer_type="normal", discount=None):
        self.id = Order._id_counter
        Order._id_counter += 1
        self.customer_name = customer_name
        self.items = items
        self.total = self.calculate_total(discount)
        self.status = "pendente"
        self.date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.customer_type = customer_type

    def calculate_total(self, discount):
        total = sum(item.total() for item in self.items)
        if discount:
            total = discount.apply(total)
        return total
