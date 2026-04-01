import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "http://books.toscrape.com/"
data = []

for page in range(1, 6):
    url = f"http://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.replace("£", "")
        rating = book.p["class"][1]
        availability = book.find("p", class_="instock availability").text.strip()

        link = book.h3.a["href"]
        full_link = base_url + "catalogue/" + link.replace("../", "")

        data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Link": full_link
        })

df = pd.DataFrame(data)
df.to_excel("books_5_pages.csv", index=False)

print("Data saved to books_5_pages.csv")
print("Total books:", len(df))