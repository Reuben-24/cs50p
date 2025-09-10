due = 50

while due > 0:
    coin = int(input(f"Amount Due: {due}\nInsert Coin: "))
    if coin == 25 or coin == 10 or coin == 5:
        due = due - coin

print(f"Change Owed: {-due}")

