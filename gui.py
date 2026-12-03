import tkinter as tk

from character import Character
from game import Game
from game_config import GameConfig

from save_manager import SaveManager


class GameWindow:

    def __init__(self):

        self.window = tk.Tk()

        self.window.title(
            "Text RPG"
        )

        self.window.geometry(
            "800x600"
        )

        self.output = tk.Text(
            self.window,
            width=90,
            height=25
        )

        self.output.pack()

        self.game = None

        self.start_button = tk.Button(
            self.window,
            text="Start Game",
            command=self.start_game
        )

        self.start_button.pack()

        self.attack_button = tk.Button(
            self.window,
            text="Attack",
            command=self.attack
        )

        self.attack_button.pack()

        self.load_button = tk.Button(
            self.window,
            text="Load Save",
            command=self.load_save
        )

        self.load_button.pack()

    def start_game(self):

        warrior = Character(
            "Warrior",
            100,
            30,
            10,
            0.15
        )

        mage = Character(
            "Mage",
            80,
            40,
            3,
            0.05
        )

        config = GameConfig(
            [
                warrior,
                mage
            ]
        )

        self.game = Game(
            config
        )

        self.output.delete(
            "1.0",
            tk.END
        )

        self.output.insert(
            tk.END,
            "Game started\n\n"
        )

    def attack(self):

        if self.game is None:
            return

        result = self.game.next_turn()

        if result == "GAME OVER":

            SaveManager.save(
                self.game
            )

            self.output.insert(
                tk.END,
                "\nGAME OVER\n"
            )

            return

        self.output.insert(
            tk.END,
            result + "\n"
        )

    def load_save(self):

        try:

            game = SaveManager.load()

            self.output.delete(
                "1.0",
                tk.END
            )

            self.output.insert(
                tk.END,
                "\n".join(
                    game.history
                )
            )

        except Exception as error:

            self.output.insert(
                tk.END,
                f"\nERROR: {error}\n"
            )

    def run(self):

        self.window.mainloop()
