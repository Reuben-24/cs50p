menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

total_cost = 0
while True:
    try:
        item = input("Item: ").title()
    except EOFError:
        print("")
        break
    if item in menu:
        cost = menu[item]
        total_cost = (total_cost + cost)
        print(f"Total: ${total_cost:.2f}")
    else:
        continue
