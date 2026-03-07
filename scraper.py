import requests
from bs4 import BeautifulSoup
import csv
import os


# ---------- STEP 1 : create folders ----------
os.makedirs("scraped_data", exist_ok=True)
os.makedirs("output", exist_ok=True)


# ---------- STEP 2 : download pages ----------
page_count = 1

while True:

    url = f"https://quotes.toscrape.com/page/{page_count}/"
    res = requests.get(url)

    soup = BeautifulSoup(res.text, "lxml")

    quotes = soup.select("div.quote")

    if not quotes:
        print("No more pages found")
        break

    with open(f"scraped_data/quotes{page_count}.html", "w", encoding="utf-8") as f:
        f.write(res.text)

    print(f"Downloaded page {page_count}")

    page_count += 1


# ---------- STEP 3 : extract life quotes ----------
life_quotes = []

for page in range(1, page_count):

    with open(f"scraped_data/quotes{page}.html", "r", encoding="utf-8") as f:
        html_content = f.read()

    soup = BeautifulSoup(html_content, "lxml")

    all_quotes = soup.select("div.quote")

    for q in all_quotes:

        tags = [tag.get_text() for tag in q.select(".tag")]

        if "life" in tags:

            text = q.select_one("span.text").get_text()
            author = q.select_one("small.author").get_text()

            life_quotes.append([text, author])


print("Total life quotes:", len(life_quotes))


# ---------- STEP 4 : save CSV ----------
with open("output/life_quotes.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow(["Quote", "Author"])

    writer.writerows(life_quotes)

print("CSV file saved successfully")