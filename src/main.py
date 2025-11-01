# yakima/src/main.py
import os
import duckdb
import pandas as pd
from helpers.utils import get_soup
from dotenv import load_dotenv

load_dotenv()

results = []

for i in range(50):
    url = f"https://books.toscrape.com/catalogue/page-{i + 1}.html"
    soup = get_soup(url)
    books = soup.find_all("article")
    for book in books:
        # result = {}
        result = {
            "title": book.find("a").find("img")["alt"],
            "price": book.find("p", class_="price_color").text[1:],
        }
        results.append(result)

df = pd.DataFrame(results)
df["price"] = df["price"].astype(float)
df.to_csv("results.csv", index=False)


conn = duckdb.connect(os.getenv("DB_FILEPATH"))
q = """
    CREATE OR REPLACE TABLE books AS
    SELECT * FROM df;
"""
conn.execute(q)


# to check
df2 = conn.sql("SELECT * FROM books;").df()
print("**********DF2**********")
print(df2.info())
conn.close()
