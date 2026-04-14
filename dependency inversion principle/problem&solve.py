

from abc import ABC


class OrderDataAccess :
    def fetch_orders():
        pass

class OrderManagementService:

    def busines_logic(self):
        self.order_data_access = OrderDataAccess()

    def do_business_logic(self):
        self.order_data_access.fetch_orders()

# to solve this 

from abc import ABC, abstractmethod


# Abstract Layer (Contract)
class DataProvider(ABC):

    @abstractmethod
    def fetch_data(self):
        pass


# Concrete Implementations
class OrderMySQLDataAccess(DataProvider):

    def fetch_data(self):
        return "Fetching data from MySQL"


class OrderMongoDataAccess(DataProvider):

    def fetch_data(self):
        return "Fetching data from MongoDB"


# Business Logic Layer
class OrderManagementService:

    def __init__(self, data_provider: DataProvider):
        self.data_provider = data_provider  # Inject dependency

    def do_business_logic(self):
        data = self.data_provider.fetch_data()
        print(f"Processing: {data}")


mysql_provider = OrderMySQLDataAccess()
mongo_provider = OrderMongoDataAccess()

service1 = OrderManagementService(mysql_provider)
service1.do_business_logic()

service2 = OrderManagementService(mongo_provider)
service2.do_business_logic()