months = {
    "January": "01",
    "February": "02",
    "March": "03",
    "April": "04",
    "May": "05",
    "June": "06",
    "July": "07",
    "August": "08",
    "September": "09",
    "October": "10",
    "November": "11",
    "December": "12"
}

def get_date():
    date = input("Date: ").strip().capitalize()
    if "," in date:
        date = date.split(" ")
        if int(date[1].strip(",")) > 31:
            raise ValueError
        new_date = ["" ,"" ,"" ]
        new_date[0] = date[2]
        new_date[1] = months[date[0]]
        if len(date[1].strip(",")) < 2:
            new_date[2] = "0" + date[1].strip(",")
        else:
            new_date[2] = date[1].strip(",")
        new_date = "-".join(new_date)
    elif "/" in date:
        date = date.split("/")
        if int(date[1]) > 31:
            raise ValueError
        if int(date[0]) > 12:
            raise ValueError
        new_date = ["" ,"" ,"" ]
        new_date[0] = date[2]
        if len(date[0].strip()) < 2:
            new_date[1] = "0" + date[0].strip()
        else:
            new_date[1] = date[0].strip()
        if len(date[1].strip()) < 2:
            new_date[2] = "0" + date[1].strip()
        else:
            new_date[2] = date[1].strip()
        new_date = "-".join(new_date)
    else:
        raise ValueError
    return new_date

def main():
    while True:
        try:
            print(get_date())
            break
        except ValueError:
            continue
        except KeyError:
            continue

main()
