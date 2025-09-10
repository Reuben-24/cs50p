from tabulate import tabulate
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams
rcParams.update({'figure.autolayout': True})

def main():
    # Display Assumptions
    print("\nINVESTMENT PROPERTY GROWTH SIMULATOR\n")
    print("Simulate the financials of an investment property, over a given time frame, based on a number of variables.\n")
    print("This simulator makes the following Assumptions")
    print("- An interest only loan is used")
    print("- The initial value of the property is equal to the purchase price")
    print("- All rates of change are constant over time (ie. inflation, interest rate, growth rate)\n")
    input("*** HIT RETURN/ENTER TO CONTINUE ***\n")

    # Collect inputs from user
    user_input = input("Enter Simulation Timeframe (years) or hit enter to use default value of 10 years: ").strip(r" %`~!@#$%^&*()_-+={[}]|\:;',<.>/?}")
    if user_input == "":
        simulation_timeframe = 10
    else:
        simulation_timeframe =  int(user_input)
    user_input = input("Enter Initial Property Value ($) or hit enter to use default value of $1000000: ").strip(r" %`~!@#$%^&*()_-+={[}]|\:;',<.>/?}")
    if user_input == "":
        initial_property_value = 1000000
    else:
        initial_property_value =  int(user_input)
    user_input = input(f"Enter Total Upfront Costs ($), ie. transfer fees, legal, inspection, LMI, etc. or hit enter to use default of 8% of property value: ").strip(r" %`~!@#$%^&*()_-+={[}]|\:;',<.>/?}")
    if user_input == "":
        upfront_expense = 0.08 * initial_property_value
    else:
        upfront_expense =  int(user_input)
    user_input = input(f"Enter initial yearly operating expense ($) or hit enter to use default of 1% of the initial property value: ").strip(r" %`~!@#$%^&*()_-+={[}]|\:;',<.>/?}")
    if user_input == "":
        initial_operating_expense_rate = 0.01
    else:
        initial_operating_expense_rate = int(user_input) / initial_property_value
    interest_rate = get_percentage_input("Interest Rate (%)", 6)
    growth_rate = get_percentage_input("Growth Rate (%)", 7)
    rental_yield = get_percentage_input("Rental Yield (%)", 4)
    loan_value_ratio = get_percentage_input("Loan to Value Ration (%)", 80)
    inflation = get_percentage_input("Inflation (%)", 3)

    # Initialise total values
    property_value = initial_property_value
    total_profit = - upfront_expense
    total_cash_flow = - ((1 - loan_value_ratio) * initial_property_value) - upfront_expense

    # Initialise dictionary to store all data
    data = {}
    data["year"] = [0]
    data["property value"] = [round(property_value)]
    data["total profit"] = [round(total_profit)]
    data["total cash flow"] = [round(total_cash_flow)]
    data["year rental revenue"] = []
    data["year growth revenue"] = []
    data["year interest expense"] = []
    data["year operating expense"] = []
    data["year revenue"] = []
    data["year expense"] = []
    data["year profit"] = []
    data["year cash flow"] = []

    # Simulate over timeframe
    for year in range(simulation_timeframe):
        # Calculate year values
        year_rental_revenue = calculate_year_rental_revenue(property_value, rental_yield)
        year_growth_revenue = calculate_year_growth_revenue(property_value, growth_rate)
        year_interest_expense = calculate_year_interest_expense(initial_property_value, loan_value_ratio, interest_rate)
        year_operating_expense = calculate_year_operating_expense(initial_operating_expense_rate, initial_property_value, inflation, year)
        year_revenue = calculate_year_revenue(property_value, rental_yield, growth_rate)
        year_expense = calculate_year_expense(initial_property_value, loan_value_ratio, interest_rate, initial_operating_expense_rate, inflation, year)
        year_profit = calculate_year_profit(property_value, rental_yield, growth_rate, initial_property_value, loan_value_ratio, interest_rate, initial_operating_expense_rate, inflation, year)
        year_cash_flow = calculate_year_cash_flow(property_value, rental_yield, initial_property_value, loan_value_ratio, interest_rate, initial_operating_expense_rate, inflation, year)

        # Increment total values
        total_profit = total_profit + year_profit
        total_cash_flow = total_cash_flow + year_cash_flow
        property_value = property_value * (1 + growth_rate)

        # Populate data lists
        data["year"].append(round(year + 1))
        data["property value"].append(round(property_value))
        data["total profit"].append(round(total_profit))
        data["total cash flow"].append(round(total_cash_flow))
        data["year rental revenue"].append(round(year_rental_revenue))
        data["year growth revenue"].append(round(year_growth_revenue))
        data["year interest expense"].append(round(year_interest_expense))
        data["year operating expense"].append(round(year_operating_expense))
        data["year revenue"].append(round(year_revenue))
        data["year expense"].append(round(year_expense))
        data["year profit"].append(round(year_profit))
        data["year cash flow"].append(round(year_cash_flow))

    # Print table for totals
    table = {"year": data["year"], "property value": data["property value"], "total profit": data["total profit"], "total cash flow": data["total cash flow"]}
    print(tabulate(table, headers=["Year", "Property Value ($)", "Total Profit ($)", "Total Cash Flow ($)"],tablefmt="heavy_grid"))

    # Print first table for yearlys
    table = {"year": data["year"][1:], "year cash flow": data["year cash flow"], "year profit": data["year profit"], "year revenue": data["year revenue"], "year expense": data["year expense"]}
    print(tabulate(table, headers=["Year", "Year Cash Flow ($)", "Year Profit ($)", "Year Revenue ($)", "Year Expense ($)"], tablefmt="heavy_grid"))

    # Print second table for yearlys
    table = {"year": data["year"][1:], "year growth revenue": data["year growth revenue"], "year rental revenue": data["year rental revenue"], "year interest expense": data["year interest expense"], "year operating expense": data["year operating expense"]}
    print(tabulate(table, headers=["Year", "Year Growth Revenue ($)", "Year Rental Revenue ($)", "Year Interest Expense ($)", "Year Operating Expense ($)"], tablefmt="heavy_grid"))

    # Generate graph for totals
    plt.plot(data["year"], data["property value"], label='Property Value', color='blue')
    plt.plot(data["year"], data["total profit"], label='Total Profit', color='red')
    plt.plot(data["year"], data["total cash flow"], label='Total Cash Flow', color='green')
    plt.xticks(np.arange(min(data["year"]), max(data["year"]) + 1, 1.0) + [0])
    total_list = data["property value"] + data["total profit"] + data["total cash flow"]
    y_min = min(total_list)
    y_max = max(total_list)
    step = (y_max - y_min) / 10
    ticks = np.arange(y_min, (y_max + step), step)
    ticks = np.append(ticks, 0)
    plt.yticks(ticks)
    plt.xlabel("Elapsed Time (Years)")
    plt.ylabel("Dollars ($)")
    plt.legend()
    plt.grid()
    plt.title("Total Property Value, Profit and Cash Flow over Time")
    plt.savefig("totalchart.pdf", format='pdf')

    # Generate first graph for yearlys
    plt.figure()
    plt.plot(data["year"][1:], data["year revenue"], label='Year Revenue', color='blue')
    plt.plot(data["year"][1:], data["year expense"], label='Year Expense', color='red')
    plt.plot(data["year"][1:], data["year profit"], label='Year Profit', color='green')
    plt.plot(data["year"][1:], data["year cash flow"], label='Year Cash Flow', color='cyan')
    plt.xticks(np.arange(min(data["year"][1:]), max(data["year"][1:]) + 1, 1.0))
    total_list = data["year revenue"] + data["year expense"] + data["year profit"] + data["year cash flow"]
    y_min = min(total_list)
    y_max = max(total_list)
    step = (y_max - y_min) / 10
    ticks = np.arange(y_min, (y_max + step), step)
    ticks = np.append(ticks, 0)
    plt.yticks(ticks)
    plt.xlabel("Elapsed Time (Years)")
    plt.ylabel("Dollars ($)")
    plt.legend()
    plt.grid()
    plt.title("Yearly Profit, Cash Flow, Revenue and Expenses over Time")
    plt.savefig("yearlychart1.pdf", format='pdf')

    # Generate second graph for yearlys
    plt.figure()
    plt.plot(data["year"][1:], data["year growth revenue"], label='Year Growth Revenue', color='green')
    plt.plot(data["year"][1:], data["year rental revenue"], label='Year Rental Revenue', color='blue')
    plt.plot(data["year"][1:], data["year interest expense"], label='Year Interest Expense', color='red')
    plt.plot(data["year"][1:], data["year operating expense"], label='Year Operating Expense', color='cyan')
    plt.xticks(np.arange(min(data["year"][1:]), max(data["year"][1:]) + 1, 1.0))
    total_list = data["year growth revenue"] + data["year rental revenue"] + data["year interest expense"] + data["year operating expense"]
    y_min = min(total_list)
    y_max = max(total_list)
    step = (y_max - y_min) / 10
    ticks = np.arange(y_min, (y_max + step), step)
    ticks = np.append(ticks, 0)
    plt.yticks(ticks)
    plt.xlabel("Elapsed Time (Years)")
    plt.ylabel("Dollars ($)")
    plt.legend()
    plt.grid()
    plt.title("Yearly Revenues/Expenses over Time")
    plt.savefig("yearlychart2.pdf", format='pdf')


# Custom Functions
def get_percentage_input(variable, default_value):
    user_input = input(f"Enter {variable} or hit enter to use default of {default_value}%: ").strip(r" %`~!@#$%^&*()_-+={[}]|\:;',<.>/?}")
    if user_input == "":
        return default_value / 100
    else:
        return int(user_input) / 100

def calculate_year_rental_revenue(property_value, rental_yield):
    return rental_yield * property_value

def calculate_year_growth_revenue(property_value, growth_rate):
    return growth_rate * property_value

def calculate_year_interest_expense(initial_property_value, loan_value_ratio, interest_rate):
    return initial_property_value * loan_value_ratio * interest_rate

def calculate_year_operating_expense(initial_operating_expense_rate, initial_property_value, inflation, year):
    return initial_operating_expense_rate * initial_property_value * (1 + inflation) ** year

def calculate_year_revenue(property_value, rental_yield, growth_rate):
    return calculate_year_rental_revenue(property_value, rental_yield) + calculate_year_growth_revenue(property_value, growth_rate)

def calculate_year_expense(initial_property_value, loan_value_ratio, interest_rate, initial_operating_expense_rate, inflation, year):
    return calculate_year_interest_expense(initial_property_value, loan_value_ratio, interest_rate) + calculate_year_operating_expense(initial_operating_expense_rate, initial_property_value, inflation, year)

def calculate_year_profit(property_value, rental_yield, growth_rate, initial_property_value, loan_value_ratio, interest_rate, initial_operating_expense_rate, inflation, year):
    return calculate_year_revenue(property_value, rental_yield, growth_rate) - calculate_year_expense(initial_property_value, loan_value_ratio, interest_rate, initial_operating_expense_rate, inflation, year)

def calculate_year_cash_flow(property_value, rental_yield, initial_property_value, loan_value_ratio, interest_rate, initial_operating_expense_rate, inflation, year):
    return calculate_year_rental_revenue(property_value, rental_yield) - calculate_year_expense(initial_property_value, loan_value_ratio, interest_rate, initial_operating_expense_rate, inflation, year)

if __name__ == "__main__":
    main()
