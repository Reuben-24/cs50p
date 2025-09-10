def convert(txt):
    txt = txt.replace(":)","🙂").replace(":(","🙁")
    return txt

def main():
    txt = input("Enter text: ")
    print(convert(txt))

main()
