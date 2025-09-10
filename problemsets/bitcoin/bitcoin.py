import json
import requests
import sys

def get_num_bitcoin():
    if len(sys.argv) < 2:
        sys.exit("Missing command-line argument")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    else:
        try:
            n = float(sys.argv[1])
        except ValueError:
            sys.exit("Command-line argument is not a number")
    return n

def get_bitcoin_price():
    try:
        response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=fc5809f8b6ff1793cca8e479f7092cf97868a9569b5b82ab41faba357c0b2c6e")
    except requests.RequestException:
        print("request exception")

    reponse = response.json()
    data = reponse["data"]
    price_one_bitcoin = float(data["priceUsd"])
    return price_one_bitcoin

def main():
    price_one_bitcoin = get_bitcoin_price()
    num_bitcoin = get_num_bitcoin()
    total_price = price_one_bitcoin * num_bitcoin
    print(f"${total_price:,.4f}")

if __name__ == "__main__":
    main()


