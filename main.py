"""Главная точка входа в проект.

Запускает:
1. Асинхронный сервер Web GUI (aiohttp).
2. Автоматический фоновый HTTPS-туннель (SSH с постоянным keepalive).
3. Telegram-бота (aiogram) с привязкой кнопки Mini App.

Всё работает в едином цикле asyncio в ОДНОЙ команде!
"""

import sys
import argparse
import asyncio
import logging
import config
from gui.web_app import WebDashboardApp
from bot.bot_service import BotRunner

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("Main")


async def run_app():
    port = 8080
    host = "127.0.0.1"

    print(f"\n=======================================================")
    print(f"🎓 UNIVERSITY DEADLINE MANAGER & TELEGRAM BOT")
    print(f"🚀 Запуск локального сервера: http://{host}:{port}")
    print(f"=======================================================\n")

    dashboard = WebDashboardApp(db_path=config.DB_PATH, token=config.BOT_TOKEN, host=host, port=port)

    try:
        await dashboard.run()
    except KeyboardInterrupt:
        pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cli", action="store_true", help="Запустить только бота")
    args = parser.parse_args()

    if args.cli:
        runner = BotRunner(token=config.BOT_TOKEN, db_path=config.DB_PATH, log_callback=print)
        asyncio.run(runner.run())
    else:
        try:
            asyncio.run(run_app())
        except (KeyboardInterrupt, SystemExit):
            print("\nПриложение остановлено.")


if __name__ == "__main__":
    main()