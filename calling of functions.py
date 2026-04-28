def welcome_message(john):
    print(f"Welcome, {john}!")

welcome_message("john")


def notify_user(name,status):
    if status == "paid":
        print(f"Hello {name}, your order is being processed.")


    elif status == "pending":
        print(f"Hello {name}, your payment is pending.")


    elif status == "cancelled":
        print(f"Hello {name}, your order has been cancelled.")


    else:
        print(f"Hello {name}, invalid order status.") 



notify_user("Alice", "paid")
notify_user("Bob", "pending")
notify_user("Charlie", "cancelled")             