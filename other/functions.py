def overall_roi(initial_value, final_value):
    return (final_value - initial_value) / initial_value

def annualized_roi(initial_value, final_value, years):
    return ((final_value / initial_value) ** (1 / years)) - 1

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)

def sum(*addends):
    sum = 0
    for i in range(len(addends)):
        sum += addends[i]
    return sum
