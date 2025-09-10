## meal



def main():
    time = input("Enter 24-hour time as #:## or ##:##: ")
    converted_time = convert(time)

    if converted_time >= 7 and converted_time <= 8:
        print("breakfast time")

    elif converted_time >= 12 and converted_time <= 13:
        print("lunch time")

    elif converted_time >= 18 and converted_time <= 19:
        print("dinner time")


## this and that

def convert(time):
    hours, minutes = time.split(":")
    converted_minutes = float(minutes) / 60
    converted_hours = float(hours)
    converted_time = converted_minutes + converted_hours
    return converted_time

#lorem i
if __name__ == "__main__":
    main()
