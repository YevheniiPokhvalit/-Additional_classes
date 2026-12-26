import json 
from datetime import datetime
from models import Hero


SAVE_FILENAME = "savegame.json"

def save_game(hero, monsters_defeated=0):
    payload = {
        "hero" : hero.to_dict(),
        "stats" : {
            "monsters_defeated" : monsters_defeated,
            "last_played" : datetime.now().strftime("%d.%m.%Y %H:%M")
        }
    }

    try:
        with open(SAVE_FILENAME, "w", encoding="utf-8") as file:
            json.dump(payload, file, indent=4, ensure_ascii=False)
        print(f"Процес зберігання")
        return True

    except OSError as err: 
        print(f"ERROR!")
        return False

        