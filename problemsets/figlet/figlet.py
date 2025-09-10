import sys
import pyfiglet
import random

fonts = pyfiglet.FigletFont.getFonts()

if (len(sys.argv[:]) == 3):
    if not (sys.argv[1] == "-f" or sys.argv[1] == "--font"):
        sys.exit("Invalid usage")
    elif not sys.argv[2] in fonts:
        sys.exit("Invalid usage")
    input = input("Input: ")
    f = pyfiglet.Figlet(font=sys.argv[2])
    print(f.renderText(input))
elif len(sys.argv[:]) == 1:
    random_index = random.randint(1,len(fonts))
    random_font = fonts[random_index]
    input = input("Input: ")
    f = pyfiglet.Figlet(random_font)
    print(f.renderText(input))
else:
    sys.exit("Invalid usage")
