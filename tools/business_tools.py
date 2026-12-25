
customers = {
    "101": {
        "name": "Ali Khan",
        "email": "ali@example.com"
    },
    "102": {
        "name": "Ahmed Raza",
        "email": "ahmed@example.com"
    },
    "103": {
        "name": "Sara Malik",
        "email": "sara@example.com"
    }
}

orders = {
    "101": {
        "order_id": "ORD101",
        "product": "Laptop",
        "status": "Shipped"
    },
    "102": {
        "order_id": "ORD102",
        "product": "Mobile Phone",
        "status": "Processing"
    },
    "103": {
        "order_id": "ORD103",
        "product": "Headphones",
        "status": "Delivered"
    }
}


def customer_lookup(customer_id):

    if customer_id not in customers:
        raise ValueError("Customer not found")

    return customers[customer_id]


def order_lookup(customer_id):

    # Intentional failure for monitoring demonstration
    if customer_id == "102":
        raise ConnectionError(
            "Order service temporarily unavailable"
        )

    if customer_id not in orders:
        raise ValueError("Order not found")

    return orders[customer_id]


def delivery_tracker(order_id):

    delivery_status = {
        "ORD101": "In transit",
        "ORD102": "Preparing for shipment",
        "ORD103": "Delivered"
    }

    if order_id not in delivery_status:
        raise ValueError("Delivery information not found")

    return delivery_status[order_id]
