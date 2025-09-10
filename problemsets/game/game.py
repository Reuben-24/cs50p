import random

def get_pos_int(prompt):
    while True:
        try:
            n = input(prompt)
            n = int(n)
            if n < 1:
                raise ValueError
        except ValueError:
            continue
        else:
            break
    return n

def main():
    level = get_pos_int("Level: ")
    random_number = random.randint(1,level)
    guess = None

    while guess != random_number:
        guess = get_pos_int("Guess: ")

        if guess < random_number:
            print("Too small!")
        elif guess > random_number:
            print("Too large!")

    print("Just right!")

if __name__ == "__main__":
    main()
