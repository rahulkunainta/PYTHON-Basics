def billing_system():
    print("Welcome to the Billing System!")
    print("================================")
    cart = []

    while True:
        print("\nOptions:")
        print("1. Add item")
        print("2. View cart")
        print("3. Remove item")
        print("4. Generate bill")
        print("5. Quit")

        choice = input("Enter your choice (1/2/3/4/5): ")

        if choice == '1':
            # Add item
            item_name = input("Enter the name of the item: ")
            try:
                item_price = float(input("Enter the price of the item: "))
                item_quantity = int(input("Enter the quantity: "))
                cart.append({"name": item_name, "price": item_price, "quantity": item_quantity})
                print(f"Added {item_quantity} x {item_name} at {item_price} each to the cart.")
            except ValueError:
                print("Invalid input. Please enter valid numbers for price and quantity.")
        
        elif choice == '2':
            # View cart
            if cart:
                print("\nYour Cart:")
                print("================================")
                for i, item in enumerate(cart, start=1):
                    print(f"{i}. {item['name']} - {item['quantity']} x {item['price']} = {item['quantity'] * item['price']}")
                print("================================")
            else:
                print("Your cart is empty.")
        
        elif choice == '3':
            # Remove item
            if cart:
                try:
                    print("\nYour Cart:")
                    for i, item in enumerate(cart, start=1):
                        print(f"{i}. {item['name']} - {item['quantity']} x {item['price']}")

                    item_to_remove = int(input("Enter the number of the item to remove: "))
                    if 1 <= item_to_remove <= len(cart):
                        removed_item = cart.pop(item_to_remove - 1)
                        print(f"Removed {removed_item['name']} from the cart.")
                    else:
                        print("Invalid choice. Please try again.")
                except ValueError:
                    print("Invalid input. Please enter a valid number.")
            else:
                print("Your cart is empty.")
        
        elif choice == '4':
            # Generate bill
            if cart:
                total_amount = 0
                print("\nBill:")
                print("================================")
                for item in cart:
                    item_total = item['quantity'] * item['price']
                    total_amount += item_total
                    print(f"{item['name']} - {item['quantity']} x {item['price']} = {item_total}")
                print("================================")
                print(f"Total Amount: {total_amount}")
                print("Thank you for shopping with us!")
                cart.clear()
            else:
                print("Your cart is empty. Add items to generate a bill.")
        
        elif choice == '5':
            # Quit
            print("Thank you for using the Billing System. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

billing_system()