""" Запускает десктопное окно (для старосты/преподавателя). """

import config
from gui.app import DeadlineManagerGUI

if __name__ == "__main__":
    app = DeadlineManagerGUI(db_path=config.DB_PATH, default_token=config.BOT_TOKEN)
    app.run()