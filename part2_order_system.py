# Order Management System

orders = []

while True:
    print("\n1. Add Order")
    print("2. View Orders")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter customer name: ")
        product = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))

        order = {
            "customer": name,
            "product": product,
            "quantity": quantity
        }

        orders.append(order)

    elif choice == "2":
        print("\nAll Orders:")
        for o in orders:
            print(o)

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
