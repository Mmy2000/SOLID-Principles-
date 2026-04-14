from PaymentStrategy import PaymentStrategy

class BankTransferStrategy(PaymentStrategy):
    def process_payment(self, amount):
        print(f"Processing bank transfer payment of amount: {amount}")