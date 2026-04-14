from PaymentStrategy import PaymentStrategy

class CreditCardStrategy(PaymentStrategy):
    def process_payment(self, amount):
        print(f"Processing credit card payment of amount: {amount}")