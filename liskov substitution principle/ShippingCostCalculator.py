from abc import ABC, abstractmethod


class ShippingCostCalculator(ABC):

    @abstractmethod
    def calculate_shipping_cost(self):
        pass