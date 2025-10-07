class OrderItem:
    def __init__(self, name: str, price: float, quantity: int, discount_strategy):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.discount_strategy = discount_strategy

    def total(self):
        return self.discount_strategy.apply(self.price, self.quantity)
