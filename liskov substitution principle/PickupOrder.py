from Order import Order

class PickupOrder(Order):
    def get_price(self):
        return self._price