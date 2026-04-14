
from abc import ABC , abstractmethod


class SubscriptionNotificationService(ABC):
    
    @abstractmethod
    def subscribe_to_new_product_availabilty(self):
        pass

    @abstractmethod
    def subscribe_to_sms_notification(self):
        pass