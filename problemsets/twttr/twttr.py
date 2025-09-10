def main():
    word = input("Input: ")
    shortened_word = shorten(word)
    print(f"Output: {shortened_word}")

def shorten(word):
    word = list(word)
    for i in range(len(word)):
        letter = word[i].lower()
        if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
            word[i] = ""
    word = "".join(word)
    return word

if __name__ == "__main__":
    main()
