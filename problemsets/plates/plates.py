def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    return (first_two_char_are_letters(s) and has_valid_num_chars(s) and has_valid_nums(s) and has_valid_chars(s))

def first_two_char_are_letters(s):
    for i in range(len(s)):
        if ((i == 0 or i == 1) and (not s[i].isalpha())):
            return False
    return True

def has_valid_num_chars(s):
    return (2 <= len(s) <= 6)

def has_valid_nums(s):
    count_num = 0
    for char in s:
        if count_num == 0 and char == "0":
            return False
        if count_num > 0 and char.isalpha():
            return False
        if char.isnumeric():
            count_num += 1
    return True

def has_valid_chars(s):
    # Check if any of the characters are not numbers or letters
    for char in s:
        if not (char.isalpha() or char.isnumeric()):
            return False
    return True

if __name__ == "__main__":
    main()
