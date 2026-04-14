# Software entities (classes, modules, functions, etc.) should be open for extension but closed for modification.


# This code violates the Open/Closed Principle because if we want to add a new product type, we need to modify the existing code in the calculate_discount method.
class DiscountCalculator:
    def calculate_discount(self, product):
        if product.type == 'electronics':
            return product.price * 0.1
        elif product.type == 'clothing':
            return product.price * 0.2
        elif product.type == 'books':
            return product.price * 0.05
        else:
            return 0
        

# To adhere to the Open/Closed Principle, we can use inheritance or composition to allow for new product types without modifying existing code.
class DiscountStrategy:
    def calculate_discount(self, product):
        pass

class ElectronicsDiscountStrategy(DiscountStrategy):
    def calculate_discount(self, product):
        return product.price * 0.1

class ClothingDiscountStrategy(DiscountStrategy):
    def calculate_discount(self, product):
        return product.price * 0.2

class BooksDiscountStrategy(DiscountStrategy):
    def calculate_discount(self, product):
        return product.price * 0.05
    
class DiscountCalculator:
    def __init__(self, strategy):
        self.strategy = strategy

    def calculate_discount(self, product):
        return self.strategy.calculate_discount(product)
    
# Now, if we want to add a new product type, we can simply create a new strategy class without modifying the existing code in the DiscountCalculator class.

# Example usage:

Product = type('Product', (object,), {
    'type': 'electronics',
    'price': 1000
})  # Simple Product class for demonstration
product = Product()

electronics_strategy = ElectronicsDiscountStrategy()
clothing_strategy = ClothingDiscountStrategy()
books_strategy = BooksDiscountStrategy()
calculator = DiscountCalculator(books_strategy)

print(calculator.calculate_discount(product))  # This will calculate the discount for electronics