import argparse
import csv
import os
import re
import time
import requests
from bs4 import BeautifulSoup

CACHE_DIR = "cache"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; Lab4Parser/1.0)"
}


def get_args():
    parser = argparse.ArgumentParser(description="Парсер стран с Википедии")
    parser.add_argument("--input", default="countries.txt", help="Входной файл со странами")
    parser.add_argument("--output", default="countries_data.csv", help="Выходной CSV-файл")
    return parser.parse_args()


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


def get_html(country, need_sleep):
    filename = country.replace(" ", "_") + ".html"
    cache_path = os.path.join(CACHE_DIR, filename)

    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as file:
            return file.read(), True

    if need_sleep:
        time.sleep(1)

    html = download_page(country)
    if html:
        os.makedirs(CACHE_DIR, exist_ok=True)
        with open(cache_path, "w", encoding="utf-8") as file:
            file.write(html)
    return html, False


def clean_area(text):
    text = text.replace("\xa0", " ")
    match = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*km", text)
    if not match:
        match = re.search(r"(\d[\d,]*(?:\.\d+)?)", text)
    if not match:
        return ""
    number = match.group(1).replace(",", "")
    return str(round(float(number)))


def clean_population(text):
    text = text.replace("\xa0", " ")
    text = re.sub(r"\([^)]*\)", "", text)

    million_match = re.search(r"(\d+(?:\.\d+)?)\s*million", text, re.IGNORECASE)
    if million_match:
        return str(round(float(million_match.group(1)) * 1_000_000))

    billion_match = re.search(r"(\d+(?:\.\d+)?)\s*billion", text, re.IGNORECASE)
    if billion_match:
        return str(round(float(billion_match.group(1)) * 1_000_000_000))

    match = re.search(r"\d[\d,]*", text)
    if not match:
        return ""
    return match.group(0).replace(",", "")


def parse_country(country, html):
    soup = BeautifulSoup(html, "html.parser")
    infobox = soup.find("table", class_="infobox")
    if not infobox:
        print(f"[{country}] Инфобокс не найден")
        return [country, "", "", ""]

    for tag in infobox.find_all(["sup", "style"]):
        tag.decompose()

    city = ""
    area = ""
    population = ""
    in_area = False
    in_population = False

    for row in infobox.find_all("tr"):
        th = row.find("th")
        td = row.find("td")
        th_text = th.get_text(" ", strip=True).lower() if th else ""
        row_class = " ".join(row.get("class", []))
        is_subrow = "mergedrow" in row_class or "mergedbottomrow" in row_class or th_text.startswith("•")

        if not city and "capital" in th_text and td:
            city = td.get_text("\n", strip=True).split("\n")[0].strip()

        if th_text.startswith("area") and not is_subrow:
            in_area = True
            in_population = False
            if td and not area:
                area = clean_area(td.get_text(" ", strip=True))
            continue

        if th_text.startswith("population") and not is_subrow:
            in_population = True
            in_area = False
            if td and not population:
                population = clean_population(td.get_text(" ", strip=True))
            continue

        if in_area:
            if is_subrow:
                if "total" in th_text and td and not area:
                    area = clean_area(td.get_text(" ", strip=True))
            else:
                in_area = False

        if in_population:
            if is_subrow:
                if "density" not in th_text and td and not population:
                    population = clean_population(td.get_text(" ", strip=True))
            else:
                in_population = False

    if not city or not area or not population:
        print(f"[{country}] Часть данных не удалось найти")

    return [country, city, area, population]


def save_csv(rows, filename):
    with open(filename, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["country", "city", "area", "population"])
        writer.writerows(rows)


def main():
    args = get_args()
    try:
        countries = read_countries(args.input)
    except FileNotFoundError:
        print(f"Файл не найден: {args.input}")
        return

    results = []
    was_request = False

    for country in countries:
        html, from_cache = get_html(country, was_request)
        if not from_cache:
            was_request = True

        if html:
            results.append(parse_country(country, html))
        else:
            results.append([country, "", "", ""])

    save_csv(results, args.output)
    print(f"Результат сохранён в {args.output}")


if __name__ == "__main__":
    main()