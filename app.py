import requests

def main():
    response = requests.get("https://uselessfacts.jsph.pl/api/v2/facts/random")
    response = response.json()
    print(response['text'])

if __name__ == "__main__":
    main()