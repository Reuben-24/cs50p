# Investment Property Growth Simulator
#### Video Demo:  https://youtu.be/-H5Zrl05b_w
This software provides a realistic imitation of the residential real estate investment market. By inputting key variables such as property value and interest rate, users can project the financial performance of an investment property over a specified timeframe.

The program calculates various revenues and expenditures associated with the property to determine crucial metrics like total profit, cash flow, and property value. This resulting data is conveniently presented to the user in both tabular and graphical formats.

## Features

* **Realistic Simulation:** Models the financials of a residential real estate investment.
* **Customizable Inputs:** Users can provide their own data or use default values.
* **Comprehensive Financial Analysis:** Calculates profit, cash flow, and property value over time.
* **Clear Output:** Presents results in both easy-to-read tables and insightful graphs.
* **Visualizations:** Generates PDF files containing charts for better understanding of the investment's performance.

## Input Parameters

Users have the flexibility to either input their own specific data or utilize pre-loaded default values. The program considers the following inputs:

* **Simulation Timeframe:** The investment period in years.
* **Initial Property Value:** The starting value of the property, which appreciates based on a provided growth rate.
* **Upfront Expenses:** One-time costs associated with purchasing the property (e.g., Stamp Duty, LMI, Conveyancing Fees, Building and Pest Inspection, Loan Establishment Fees, Mortgage Registration Fee, Land Transfer Fee, Buyer's Agent Fees, Valuation Fees).
* **Projected First Year Operating Expenses:** Annual costs associated with the property (e.g., Property Management Fees, Council Rates, Water Rates, Land Tax, Building Insurance, Landlord Insurance, Body Corporate Fees, Maintenance and Repairs, Gardening and Cleaning, Advertising Costs, Lease Renewal Fees, Legal and Accounting Fees, Vacancy Costs). These expenses are initially converted to a percentage of the property's value and then increase annually with the inflation rate.
* **Interest Rate** The interest rate on the aquired capital to finance the investment. The simulation assumes an interest-only loan, meaning the loan principal remains constant. The interest rate is assumed to remain constant throughout the simulation.
* **Loan to Value Ratio (LVR)** The Proportion of the initial property's value that has been borrowed.
* **Rental Yield:** The proportion of the property's value that is collected in rent each year, assumed to remain constant throughout the simulation.
* **Growth Rate:** The rate of appreciation of the real estate's value, assumed to remain constant throughout the simulation.
* **Inflation Rate:** The general rate of inflation, used to increment the operating expenses over time and assumed to remain constant throughout the simulation.

## Output Variables

Using the provided inputs, the program calculates and tracks the following variables on a yearly basis:

* Current Property Value
* Total Accumulated Profit/Loss
* Total Accumulated Cash Flow
* Yearly Rental Revenue
* Yearly Growth Revenue
* Yearly Interest Expense
* Yearly Operating Expense
* Total Yearly Revenue
* Total Yearly Expense
* Yearly Profit
* Yearly Cash Flow

## Output Presentation

Upon execution, the program provides the following outputs:

* **Tablular Data:** Tables containint the year-by-year results for all calculated variables, displayed within the terminal.
* **Graphical Data:** Three PDF files containing illustrative graphs are generated in the current directory for enhanced visualization.

The tabular and graphical outputs are organized into three distinct groups for improved readability.

## Files Included

The program's functionality is contained within the following files:

* `project.py`: The main Python script housing the program's logic and functions.
* `test_project.py`: A suite of unit tests designed to ensure the reliability of the functions in `project.py`.
* `requirements.txt`: A list of external Python libraries required to run `project.py`.
* `README.md`: This file, containing the current program description.

## Generated Files

Upon running `project.py`, the following PDF files containing the generated graphs will be created in the current directory:

* `totalchart.pdf`
* `yearlychart1.pdf`
* `yearlychart2.pdf`
