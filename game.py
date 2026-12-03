class Game:

    def __init__(
        self,
        config
    ):

        self.config = config

        self.history = []

        self.current_player = 0

        self.finished = False

    def next_turn(self):

        if self.finished:

            return "GAME OVER"

        attacker = (
            self.config
            .characters[
                self.current_player
            ]
        )

        defender = (
            self.config
            .characters[
                1 -
                self.current_player
            ]
        )

        damage = attacker.attack(
            defender
        )

        result = (
            f"{attacker.name} "
            f"dealt "
            f"{damage:.1f} "
            f"damage"
        )

        self.history.append(
            result
        )

        if not defender.is_alive():

            self.finished = True

            self.history.append(
                "GAME OVER"
            )

            return "GAME OVER"

        self.current_player = (
            1 -
            self.current_player
        )

        return result
