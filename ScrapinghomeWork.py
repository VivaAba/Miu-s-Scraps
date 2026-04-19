import requests
from bs4 import BeautifulSoup

import csv

url = "https://www.miu.edu.mn/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

news = soup.find_all("div", class_="relative lg:col-span-3")

with open("news.csv", "w", newline = "", encoding="utf-8") as file:

    writer = csv.writer(file)
    writer.writerow(["Title and Description"])
    for new in news:
            
            name = new.find("p").text
            opis = new.find("p", class_="mt-2 line-clamp-4 max-w-lg text-sm/6 text-gray-600").text
            writer.writerow([name, opis])