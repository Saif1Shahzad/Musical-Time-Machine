from bs4 import BeautifulSoup
import os

import utils.transport
import utils.session
def parse_songs_from_html(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")

    song_elements = soup.select("li ul li h3#title-of-a-story")
    songs = [element.get_text(strip=True) for element in song_elements]

    return songs

if __name__ == "__main__":
    date = input("Enter the date of the songs HTML file (Format: YYYY-MM-DD): ")
    file_path = f"songs_{date}.html"
    if not os.path.exists(file_path):
        print(f"The file {file_path} does not exist. Please run the song HTML request script first.")
    else:
        songs = parse_songs_from_html(file_path)
        print(f"Billboard Hot 100 songs for {date}:")
        for index, song in enumerate(songs, start=1):
            print(f"{index}. {song}")