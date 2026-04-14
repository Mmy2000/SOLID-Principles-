
from SubscriptionNotificationService import SubscriptionNotificationService
from userManagement import UserManagement


class Customer(UserManagement,SubscriptionNotificationService):

    def __init__(self,name,email):
        self.__name = name
        self.__email = email

    def get_name(self):
        return self.__name
    
    def get_email(self):
        return self.__email
    
    def subscribe_to_new_product_availabilty(self):
        print("subscribing to new product availabilty")

    def subscribe_to_sms_notification(self):
        print("subscribing to sms .....")

    def update_user_profile(self):
        print(f"updating user profile {self.get_name()}")
    
    def change_password(self,new_password):
        print(f"updating user : {self.get_name()}")