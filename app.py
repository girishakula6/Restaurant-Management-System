print("Welcome to Restaurant Management System")

while True:
    print("\n1. Show Menu")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Chicken Biryani - ₹150")
        print("Burger - ₹80")
        print("Fried Rice - ₹120")

    elif choice == "2":
        print("Thank you")
        break

    else:
        print("Invalid choice")