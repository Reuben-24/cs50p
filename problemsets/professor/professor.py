import random


def main():
    level = get_level()

    score = 0
    for i in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        correct_answer = x + y


        user_answer = None
        i = 0
        while (user_answer != correct_answer and i < 3):
            try:
                user_answer = int(input(f"{x} + {y} = "))
                if correct_answer == user_answer:
                    score += 1
                else:
                    raise ValueError
            except ValueError:
                print("EEE")
            i = i + 1

        if i == 3:
            print(f"{x} + {y} = {correct_answer}")

    print(f"Score: {score}")

def get_level():
    while True:
        try:
            level = input("Level: ")
            level = int(level)
            if not level in [1, 2, 3]:
                raise ValueError
        except ValueError:
             continue
        else:
             break
    return level

def generate_integer(level):
    if level == 1:
        return random.randint(0,9)
    elif level == 2:
        return random.randint(10,99)
    else:
        return random.randint(100,999)

if __name__ == "__main__":
    main()
