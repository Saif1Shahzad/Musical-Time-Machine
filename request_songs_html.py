import requests
from bs4 import BeautifulSoup


date = input("Enter an year in which you want to go (Format: YYYY-MM-DD): ")
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0;Win64; x64)",
    "Webkit-Version": "537.36 (KHTML, like Gecko)",
}
response = requests.get(f"https://www.billboard.com/charts/hot-100/{date}/", headers=headers)
song_data = response.text
soup = BeautifulSoup(song_data, "html.parser")

with open(f"songs_{date}.html", "w", encoding="utf-8") as file:
    file.write(soup.prettify())
print(f"Billboard Hot 100 songs for {date} have been saved to songs_{date}.html")