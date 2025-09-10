import re

def main():
    print(parse(input("HTML: ")))


def parse(s):
    try:
        pattern = r"<iframe.*src=\"https?://(?:www\.)?youtube\.com/embed/(.+?)\""
        match = re.search(pattern, s)
        url = f"https://youtu.be/{match.group(1)}"
    except AttributeError:
        return None
    return url

if __name__ == "__main__":
    main()
