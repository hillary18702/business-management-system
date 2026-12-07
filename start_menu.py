def start_menu():

    print("===================================")
    print("BUSINESS MANAGEMENT SYSTEM")
    print("WELCOME TO OUR SYSTEM!")

    print("ACTIVITIES")
    print("1.Manage products")
    print("2.Manage sales")
    print("3.Manage customers")
    print("4.Manage suppliers")
    print("5. View reports")
    print("6. Exit")

    choice = int(input("choose the activity you want to perform (1-6): "))
    print("You've selected: ", choice)

    if choice==1:
        print("Opening product management")

    elif choice ==2:
        print("Opening sales management")

    elif choice == 3:
        print("Opening customers management")

    elif choice== 4:
        print("Opening suppliers management")

    elif choice==5:
        print("viewing reports")

    elif choice ==6:
        print("Thank you for using our system. Goodbye!")

    else:
        print("Invalid choice. Enter a valid choice")
