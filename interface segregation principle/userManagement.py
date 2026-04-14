from abc import ABC, abstractmethod

class UserManagement(ABC):

    @abstractmethod
    def update_user_profile(self):
        pass
    
    @abstractmethod
    def change_password(self,new_password):
        pass
