from CreditCardStrategy import CreditCardStrategy
from PaypalStrategy import PaypalStrategy
from BankTransferStrategy import BankTransferStrategy

class PaymentProcessor:

    def __init__(self , payment_strategy):
        self.payment_strategy = payment_strategy

    def process_payment(self, amount):
        self.payment_strategy.process_payment(amount)


example_usage = PaymentProcessor(CreditCardStrategy())
example_2_usage = PaymentProcessor(PaypalStrategy())
example_3_usage = PaymentProcessor(BankTransferStrategy())
example_usage.process_payment(100)
example_2_usage.process_payment(200)
example_3_usage.process_payment(300)