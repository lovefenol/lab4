import time
import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; Lab4Parser/1.0)"
}


def read_countries(filename):
    countries = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            name = line.strip()
            if name:
                countries.append(name)
    return countries


def download_page(country):
    url = "https://en.wikipedia.org/wiki/" + country.replace(" ", "_")
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code != 200:
            print(f"[{country}] Ошибка ответа сервера: {response.status_code}")
            return None
        return response.text
    except requests.RequestException as error:
        print(f"[{country}] Сетевая ошибка: {error}")
        return None


def main():
    countries = read_countries("countries.txt")
    for i, country in enumerate(countries):
        if i > 0:
            time.sleep(1)
        html = download_page(country)
        if html:
            print(f"[{country}] Страница загружена")


if __name__ == "__main__":
    main()