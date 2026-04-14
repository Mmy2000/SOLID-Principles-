from Order import Order
from ShippingCostCalculator import ShippingCostCalculator

class DeliveryOrder(Order, ShippingCostCalculator):
    def calculate_shipping_cost(self):
        return self._price + self.SHIPPING_COST