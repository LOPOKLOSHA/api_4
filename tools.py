import os
import requests
from pathlib import Path
from bs4 import BeautifulSoup
from sanitize_filename import sanitize


def download_image(song_artist, song_image_url, song_name):
    folder_path = f'songs/{song_artist}/images'
    os.makedirs(folder_path,exist_ok=True)
    song, extension = os.path.splitext(song_image_url)
    file_name = sanitize(f'{song_name}{extension}')
    file_path = os.path.join(folder_path, file_name)
    response = requests.get(song_image_url)
    response.raise_for_status()
    with open(file_path, 'wb') as file:
        file.write(response.content)


def download_lyrics(song_artist, lyrics_url, song_name):
    folder_path = f'songs/{song_artist}/lyrics'
    os.makedirs(folder_path,exist_ok=True)
    response = requests.get(lyrics_url)
    bs = BeautifulSoup(response.text,"lxml")
    lyrics = bs.find('div', 'Lyrics__Container-sc-c1895f55-1')
    lyrics.find('div','LyricsHeader__Container-sc-347d044d-1').decompose()
    lyrics = lyrics.get_text(separator = '\n')
    file_name = sanitize(f'{song_name}.txt')
    file_path = os.path.join(folder_path, file_name)
    with open(file_path, 'w', encoding = 'utf8') as file:
        file.write(lyrics)
