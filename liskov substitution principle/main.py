from DeliveryOrder import DeliveryOrder
from PickupOrder import PickupOrder

delivery_order = DeliveryOrder("Laptop", 1000)
pickup_order = PickupOrder("Phone", 500)

print(delivery_order.calculate_shipping_cost())
print(pickup_order.get_price())