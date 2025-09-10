import sys

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")
    else:
        try:
            num_lines = count_lines(sys.argv[1])
        except FileNotFoundError:
            sys.exit("File does not exist")
    print(num_lines)

def count_lines(filename):
    with open(filename) as file:
        count = 0
        for line in file:
            if line.lstrip().startswith("#"):
                continue
            elif line.isspace():
                continue
            else:
                count += 1
    return count

if __name__ == "__main__":
    main()
