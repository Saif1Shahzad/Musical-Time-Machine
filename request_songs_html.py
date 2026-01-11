import requests


date = input("Enter an year in which you want to go (Format: YYYY-MM-DD): ")
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0;Win64; x64)",
    "Accept" : "text/html,application/xhtml+xml,application/xml;",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "en-US,en;q=0.9",
    "Cache-Control": "max-age=0",
}

response = requests.get(f"https://www.billboard.com/charts/hot-100/{date}/", headers=headers)
song_data = response.text

with open(f"songs_{date}.html", "w", encoding="utf-8") as file:
    file.write(song_data)
print(f"Billboard Hot 100 songs for {date} have been saved to songs_{date}.html")