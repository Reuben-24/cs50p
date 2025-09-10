expression = input("Enter arithmatic expression: ")
expression = expression.strip()
x, y, z = expression.split(" ")
x = int(x)
z = int(z)

if y == "+":
    print(round(float(x + z),1))
elif y == "-":
    print(round(float(x - z),1))
elif y == "*":
    print(round(float(x * z),1))
elif y == "/":
    print(round(float(x / z),1))
