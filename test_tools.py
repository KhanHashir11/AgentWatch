
from tools.business_tools import (
    customer_lookup,
    order_lookup,
    delivery_tracker
)

print("Customer:", customer_lookup("101"))

print("Order:", order_lookup("101"))

print("Delivery:", delivery_tracker("ORD101"))

# Test intentional failure
try:
    order_lookup("102")
except Exception as e:
    print("Detected error:", e)
