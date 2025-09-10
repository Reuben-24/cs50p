import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    # Search input to ensure it is valid
    pattern = r"^((?:(?:[1-9]|1[0-2])|(?:(?:[1-9]:[0-5]\d)|(?:1[0-2]:[0-5]\d))) (?:AM|PM)) to ((?:(?:[1-9]|1[0-2])|(?:(?:[1-9]:[0-5]\d)|(?:1[0-2]:[0-5]\d))) (?:AM|PM))$"
    match = re.search(pattern, s)

    # If valid proceed to reformat time
    if match:
        # Convert first time
        first_time, second_time = match.group(1), match.group(2)
        if "AM" in first_time:
            first_time = first_time.split()[0]
            if len(first_time) < 3:
                if first_time == "12":
                    first_time = "00"
                first_time = f"{first_time.zfill(2)}:00"
            else:
                if first_time == "12:00":
                    first_time = "00:00"
                first_time = f"{first_time.zfill(5)}"
        else:
            first_time = first_time.split()[0]
            if len(first_time) < 3:
                if first_time == "12":
                    pass
                else:
                    first_time = str(int(first_time) + 12)
                first_time = f"{first_time.zfill(2)}:00"
            else:
                if first_time == "12:00":
                    pass
                else:
                    hours, minutes = first_time.split(":")
                    hours = str(int(hours) + 12)
                    first_time = ":".join((hours, minutes))
                first_time = f"{first_time.zfill(2)}"

        # Convert second time
        if "AM" in second_time:
            second_time = second_time.split()[0]
            if len(second_time) < 3:
                if second_time == "12":
                    second_time = "00"
                second_time = f"{second_time.zfill(2)}:00"
            else:
                if second_time == "12:00":
                    second_time = "00:00"
                second_time = f"{second_time.zfill(5)}"
        else:
            second_time = second_time.split()[0]
            if len(second_time) < 3:
                if second_time == "12":
                    pass
                else:
                    second_time = str(int(second_time) + 12)
                second_time = f"{second_time.zfill(2)}:00"
            else:
                if second_time == "12:00":
                    pass
                else:
                    hours, minutes = second_time.split(":")
                    hours = str(int(hours) + 12)
                    second_time = ":".join((hours, minutes))
                second_time = f"{second_time.zfill(5)}"

        return f"{first_time} to {second_time}"
    else:
        raise ValueError

if __name__ == "__main__":
    main()
