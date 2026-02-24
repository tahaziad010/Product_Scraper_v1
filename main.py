import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

books = []

def get_rating(star_class):
    ratings = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }
    for key in ratings:
        if key in star_class:
            return ratings[key]
    return 0


print("Starting scraping...\n")

page = 1

while True:
    url = BASE_URL.format(page)
    response = requests.get(url)

    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "html.parser")
    items = soup.find_all("article", class_="product_pod")

    if not items:
        break

    for item in items:
        title = item.h3.a["title"]
        price = item.find("p", class_="price_color").text.strip()
        rating_class = item.find("p", class_="star-rating")["class"]
        rating = get_rating(rating_class)

        books.append({
            "Title": title,
            "Price": price,
            "Rating": rating
        })

    print(f"Scraped page {page}")
    page += 1
    time.sleep(1)  # عشان منضغطش على الموقع

df = pd.DataFrame(books)
df.to_csv("books_full_data.csv", index=False)

print("\nScraping completed successfully!")
print(f"Total books scraped: {len(books)}")
print("Data saved to books_full_data.csv")