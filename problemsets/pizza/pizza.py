import sys
from tabulate import tabulate
import csv

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")
    else:
        try:
            table = get_table(sys.argv[1])
        except FileNotFoundError:
            sys.exit("File does not exist")
        print(table)

def get_table(filename):
    list = []
    with open(filename, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            list.append(row)
        return tabulate(list[1:], headers=list[0], tablefmt="grid")

if __name__ == "__main__":
    main()
