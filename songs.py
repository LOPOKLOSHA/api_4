import os
import requests
import argparse
from dotenv import load_dotenv
from tools import download_image, download_lyrics


def get_song_by_id(api_key, song_id):
    url = f'https://api.genius.com/songs/{song_id}'
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    song = response.json()['response']['song']
    song_name = song['title']
    song_artist = song['artist_names']
    song_lyrics_url = song['url']
    song_image_url = song['header_image_url']
    song_date = song['release_date_for_display']
    print(f'Название: {song_name}')
    print(f'Музыкант: {song_artist}')
    print(f'Ссылка на текст: {song_lyrics_url}')
    print(f'Ссылка на изображение: {song_image_url}')
    print(f'Дата выхода: {song_date}\n')
    download_image(song_artist, song_image_url, song_name)
    download_lyrics(song_artist, song_lyrics_url, song_name)


def main():
    load_dotenv()
    api_key = os.getenv('API_KEY')
    parser = argparse.ArgumentParser(description='Этот скрипт выводит информацию о песне по её id')
    parser.add_argument('--id', type=str, help='Введите id песни', default='378195')
    args = parser.parse_args()
    get_song_by_id(api_key, args.id)


if __name__ == '__main__':
    main()
    