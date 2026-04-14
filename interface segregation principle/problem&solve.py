from abc import ABC, abstractmethod

class TaskManager(ABC) :

    @abstractmethod
    def create_task(self,taskName):
        pass

    @abstractmethod
    def assign_task(self,taskName,assignee):
        pass

    @abstractmethod
    def send_notification(self,message,recipient):
        pass

class TaskService(TaskManager):
    
    def create_task(self,taskName):
        pass

    def assign_task(self,taskName,assignee):
        pass

    def send_notification(self,message,recipient):
        pass

# to solve this 

class TaskManager(ABC):

    @abstractmethod
    def create_task(self,taskName):
        pass

    @abstractmethod
    def assign_task(self,taskName,assignee):
        pass

class NotificationService(ABC):

    @abstractmethod
    def send_notification(self,message,recipient):
        pass

class TaskService(TaskManager,NotificationService):

    def create_task(self,taskName):
        pass

    def assign_task(self,taskName,assignee):
        pass

    def send_notification(self,message,recipient):
        pass

# now we solve interface segregation violations but violates single responsibility task manager class create or handle two types of methods
# to solve it 

from abc import ABC, abstractmethod


# Interfaces
class TaskManager(ABC):

    @abstractmethod
    def create_task(self, task_name):
        pass

    @abstractmethod
    def assign_task(self, task_name, assignee):
        pass


class NotificationService(ABC):

    @abstractmethod
    def send_notification(self, message, recipient):
        pass


# Implementations
class TaskService(TaskManager):

    def create_task(self, task_name):
        print(f"Task '{task_name}' created")

    def assign_task(self, task_name, assignee):
        print(f"Task '{task_name}' assigned to {assignee}")


class EmailNotificationService(NotificationService):

    def send_notification(self, message, recipient):
        print(f"Email sent to {recipient}: {message}")