
class Order:
    
    SHIPPING_COST = 5

    def __init__(self, name, price):
        self._name = name
        self._price = price

    def getName(self):
        return self._name
    
    def getPrice(self):
        return self._price
