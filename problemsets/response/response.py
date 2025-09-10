from validator_collection import is_email

def main():
    if is_email(input("What's your email address? ")):
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()
