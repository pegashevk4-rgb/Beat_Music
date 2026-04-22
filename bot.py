import os
import asyncio
import logging

from urllib.parse import urlparse
from dotenv import load_dotenv
from yandex_music import Client
from aiogram import Bot, Dispatcher, F
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
YANDEX_MUSIC_TOKEN = os.getenv("YANDEX_MUSIC_TOKEN")

logging.basicConfig(level=logging.INFO)

dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привет! 👋\n"
        "Пришли мне ссылку на трек в Яндекс.Музыке, а я верну информацию о нём."
    )


def parse_yandex_music_url(url: str) -> int | None:
    """
    Принимает ссылку на трек Яндекс.Музыки и возвращает track_id,
    либо None, если формат ссылки не подошёл.
    Ожидаемый формат:
    https://music.yandex.ru/album/<album_id>/track/<track_id>
    """
    try:
        parsed = urlparse(url)
        if "music.yandex" not in parsed.netloc:
            return None

        parts = parsed.path.strip("/").split("/")

        # ожидаем формат: album/<album_id>/track/<track_id>
        if len(parts) < 4:
            return None

        if parts[0] != "album" or parts[2] != "track":
            return None

        track_id = int(parts[3])
        return track_id
    except Exception:
        return None


def get_track_info_from_yandex_link(url: str) -> tuple[str, str, int]:
    """
    Получает информацию о треке Яндекс.Музыки по ссылке:
    (название, артист, длительность в секундах)
    """
    track_id = parse_yandex_music_url(url)
    if track_id is None:
        raise ValueError("Неверный формат ссылки на Яндекс.Музыку")

    client = Client(YANDEX_MUSIC_TOKEN).init()
    track = client.tracks(track_id)[0]

    title = track.title
    artist = ", ".join(a.name for a in track.artists)
    duration_sec = track.duration_ms // 1000 if track.duration_ms is not None else 0

    return title, artist, duration_sec


@dp.message(F.text)
async def handle_link(message: Message):
    text = message.text.strip()

    if parse_yandex_music_url(text) is None:
        await message.answer(
            "Похоже, это не ссылка на трек Яндекс.Музыки в формате "
            "`https://music.yandex.ru/album/.../track/...`.\n"
            "Пришли, пожалуйста, полную ссылку на трек.",
            parse_mode=None,
        )
        return

    try:
        title, artist, duration_sec = get_track_info_from_yandex_link(text)
        minutes = duration_sec // 60
        seconds = duration_sec % 60
        duration_str = f"{minutes}:{seconds:02d}" if duration_sec > 0 else "не удалось определить"

        await message.answer(
            f"Нашёл трек по ссылке 🎵\n\n"
            f"<b>Название:</b> {title}\n"
            f"<b>Артист:</b> {artist}\n"
            f"<b>Длительность:</b> {duration_str}"
        )
    except Exception as e:
        logging.exception("Ошибка при получении данных трека: %s", e)
        await message.answer(
            "Нашёл трек по ссылке 🎵\n\n"
            "<b>Название:</b> не удалось определить (ошибка при запросе к Яндекс.Музыке)\n"
            "<b>Артист:</b> не удалось определить\n"
            "<b>Длительность:</b> не удалось определить\n\n"
            "Ссылка корректная, но не получилось забрать данные из Яндекс.Музыки."
        )


async def main():
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
