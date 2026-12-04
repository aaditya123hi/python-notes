#  concession stand program

# dictionary {key: value}
menu = {"pizza": 3.00,
        "nachos":4.50,
        "popcorn": 6.00,
        "fries": 4.53,
        "soda": 2.00,
        "lamonade": 4.25}
cart =[]
total = 0
print("-----------MENU-----------")
for key, value in menu.items():
    print(f"{key} : ${value:.2f}")
print("-----------MENU-----------")

while True:
    food = input("select an item (q to quit): ")
    if food == "q":
        break
    elif food in menu:
        cart.append(food)
        total += menu[food]
        print(f"{food} added to cart")
    else:
        print("Invalid input")

print("-----------CART-----------")
for item in cart:
    print(item, end=" ")
print()
print(f"Total: ${total:.2f}")