
class PaymentProcessor:

    def process_payment(self, order, payment_details):
        # Process the payment for the order
        print(f"Processing payment for order: {order} with payment details: {payment_details}")
        if payment_details["type"] == "credit_card":
            print("Processing credit card payment")
        elif payment_details["type"] == "paypal":
            print("Processing PayPal payment")
        elif payment_details["type"] == "bank_transfer":
            print("Processing bank transfer payment")
        else:
            print("Unsupported payment type")