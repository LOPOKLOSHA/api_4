import os
import requests
import argparse
from dotenv import load_dotenv
from tools import download_image, download_lyrics


def get_song_by_search(api_key, search):
    url = 'https://api.genius.com/search'
    params = {
        'q': f'{search}'
    }
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    hits = response.json()['response']['hits']
    for hit in hits:
        song = hit['result']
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
    parser = argparse.ArgumentParser(description='Этот скрипт выводит информацию по названию песни или имени его исполнителя')
    parser.add_argument('--search', type=str, help='Введите название песни или имя исполнителя', default='Kendrick Lamar')
    args = parser.parse_args()
    get_song_by_search(api_key, args.search)


if __name__ == '__main__':
    main()
