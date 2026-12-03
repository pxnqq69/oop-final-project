class Turn:

    def __init__(
        self,
        attacker,
        defender
    ):

        self.attacker = attacker

        self.defender = defender

    def begin_turn(self):

        damage = (
            self.attacker.attack(
                self.defender
            )
        )

        return (
            f"{self.attacker.name} "
            f"dealt "
            f"{damage:.1f} "
            f"damage"
        )
