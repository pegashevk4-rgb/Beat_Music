# Beat music — Telegram бот для Яндекс.Музыки

Бот принимает ссылку на трек в Яндекс.Музыке и возвращает название, исполнителя и длительность трека.

## Стек

- Python 3
- aiogram 3
- yandex-music
- python-dotenv

## Как запустить

1. Клонировать репозиторий:

   ```bash
   git clone https://github.com/pegashevk4-rgb/Beat_Music.git
   cd Beat_Music

2. Создать и активировать виртуальное окружение.
3. Установить зависимости:
pip install -r requirements.txt

4. Создать файл .env по образцу .env.example и указать свои токены:
BOT_TOKEN=ВАШ_TELEGRAM_BOT_TOKEN
YANDEX_MUSIC_TOKEN=ВАШ_YANDEX_MUSIC_TOKEN

5. Запустить бота:
python bot.py