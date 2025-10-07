class DiscountStrategy:
    def apply(self, price, quantity=1):
        raise NotImplementedError

class NormalDiscount(DiscountStrategy):
    def apply(self, price, quantity=1):
        return price * quantity

class TenPercentDiscount(DiscountStrategy):
    def apply(self, price, quantity=1):
        return price * quantity * 0.9

class TwentyPercentDiscount(DiscountStrategy):
    def apply(self, price, quantity=1):
        return price * quantity * 0.8

class VipDiscount:
    def apply(self, total):
        return total * 0.95
