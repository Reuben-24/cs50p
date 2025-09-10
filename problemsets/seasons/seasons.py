from datetime import date
import sys
import inflect
p = inflect.engine()


def main():
    dob = input("Date of Birth: ")
    # print age in words
    print(f"{get_age_in_minutes_in_words(dob).capitalize()} minutes")


def get_age_in_minutes_in_words(dob):
    # get DoB and validate that the given date is of the desired format
    try:
        dob = date.fromisoformat(dob)
    except:
        sys.exit("Invalid date")

    # get todays date and user date of birth
    today_date = date.today()

    # calculate difference between dob and today's date
    age = today_date - dob

    # convert to int num days
    age = int(str(age).split()[0])

    # convert to int num minutes
    age = age * 1440

    # convert to words
    age_words = p.number_to_words(age, andword="")

    return age_words


if __name__ == "__main__":
    main()
