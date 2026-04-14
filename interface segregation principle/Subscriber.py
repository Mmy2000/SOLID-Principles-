
from SubscriptionNotificationService import SubscriptionNotificationService


class Subscriber(SubscriptionNotificationService):

    email = ""

    def subscribe_to_new_product_availabilty(self):
        print("subscribing to new product availabilty")

    def subscribe_to_sms_notification(self):
        print("subscribing to sms .....")
