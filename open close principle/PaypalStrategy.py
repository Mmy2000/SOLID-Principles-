from PaymentStrategy import PaymentStrategy

class PaypalStrategy(PaymentStrategy):
    def process_payment(self, amount):
        print(f"Processing PayPal payment of amount: {amount}")