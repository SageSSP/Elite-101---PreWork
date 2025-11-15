# David Parker

print("Welcome to our store’s online clothing returns!")
print("I'm here to help you with returns or exchanges.")
print()

name = input("Please, enter your name:  ")
print(f"Nice to meet you, {name}!")

print("\nWhat would you like to do today?")
print("1 - Return an item")
print("2 - Exchange an item")
choice = input("Enter 1 or 2: ")

# Return process
if choice == "1":
    print("\nOkay, let's start your return process.")

    receipt = input("Do you have your receipt or order number? (yes/no): ").lower()
    if receipt == "yes":
        print("Great! That makes it easier.")
    else:
        print("No problem, but you’ll need to provide extra details like the purchase date.")

    reason = input("What is the reason for your return? (e.g., wrong size, damaged, etc.): ")

    print("\nWe accept returns within 30 days of delivery.")
    print("Please make sure the item is unused and in original packaging.")

    refund = input("Where would you like your refund? (1 - Original payment method, 2 - Store credit): ")
    if refund == "1":
        print("Refund will be processed to your original payment method in 5–7 business days.")
    elif refund == "2":
        print("Refund will be issued as store credit, available immediately after approval.")
    else:
        print("Invalid choice, defaulting to original payment method.")

    print(f"\nThanks, {name}! Your return request for '{reason}' has been recorded.")

# Exchange process
elif choice == "2":
    print("\nLet's help you exchange your item!")

    receipt = input("Do you have your receipt or order number? (yes/no): ").lower()
    if receipt == "yes":
        print("Perfect! That helps speed things up.")
    else:
        print("No worries, well still try to assist you.")

    item = input("What item would you like to exchange?: ")
    reason = input("Reason for exchange (e.g., too small, color issue, etc.): ")

    print("\nWe accept exchanges within 30 days of delivery.")
    print("All exchanged items must be unused and in original packaging.")

    print("\nSmart Exchange Suggestions:")
    if "small" in reason.lower():
        print("- You might try one size larger.")
    elif "large" in reason.lower():
        print("- You might try one size smaller.")
    elif "color" in reason.lower():
        print("- Consider our new seasonal colors for a fresh look!")
    elif "damaged" in reason.lower():
        print("- Well send you a replacement of the same item free of charge.")
    else:
        print("- Well help you find the best replacement option.")

    print(f"\nThanks, {name}! Your exchange request for '{item}' has been submitted.")

else:
    print("\nSorry, thats not a valid option. Please restart the chatbot and enter 1 or 2 next time.")

print("\nThank you for shopping with us! ")