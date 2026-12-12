def header(name):
    print("*****************************")
    print("Welcome to", name     )
    print("*****************************")


def option():
    print("""1: Add item
2: Show cart
3: Calculate total total
4: Exit""")



menu = {
"Pizza":      8.00,
"Chips":      5.99, 
"Biscuit":    6.50,
"Water":      2.99,
"Coffee":     5.00}
    

items = []
total = 0    



while True:
    print()
    header("Shopping Cart System")
    print()


    option()
    print()


    choice = input("Enter your choice: ")
    print()

    if choice == "1":
        print("*************Menu*************")
        for key, value in menu.items():
            print(f"{key:10} {value}")

        print()
        buy = input("Enter your item: ").capitalize()  
        print() 

        while not buy in menu.keys():
            buy = input("Enter a valid item: ").capitalize()
            print()
        else:
                
            number = int(input("Enter the number of items: "))
            print()
            while number <=0:
                number = int(input("Enter the number of items: "))
                print()
    
            items.append((f"{number} {buy}"))
            print()
            print(f"You purchased {number} {buy}.")
            number = int(number)
            total += number * menu[buy]

    elif choice == "2":
        if items == []:
            print("*********Your Cart*********")
            print()
            print("You have bought nothing yet! ")
        else:    
            print("*****Your Cart*****")
            print()
            for item in items:
                print(item)    

    elif choice == "3":
        if total == 0:
            print("Your total is 0.00")
            print()
        else:    
            print(f"Your total is ${total:.2f}.")

    elif choice == "4":
        print("Have a nice day!")
        print()
        break

    else:
        print("Enter a valid number please.") 