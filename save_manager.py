import json

from character import Character
from game import Game
from game_config import GameConfig


class SaveManager:

    @staticmethod
    def save(game):

        data = {

            "history":
                game.history,

            "characters": [

                {
                    "name": x.name,
                    "health": x.health,
                    "damage": x.damage,
                    "armor": x.armor,
                    "resist": x.resist
                }

                for x
                in game.config.characters
            ]
        }

        with open(
            "save.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

    @staticmethod
    def load():

        with open(
            "save.json",
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        characters = []

        for char in data[
            "characters"
        ]:

            characters.append(

                Character(
                    char["name"],
                    char["health"],
                    char["damage"],
                    char["armor"],
                    char["resist"]
                )

            )

        config = GameConfig(
            characters
        )

        game = Game(
            config
        )

        game.history = data[
            "history"
        ]

        return game
