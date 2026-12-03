class Character:

    def __init__(
        self,
        name,
        health,
        damage,
        armor,
        resist
    ):

        self.name = name

        self.health = health

        self.damage = damage

        self.armor = armor

        self.resist = resist

    def attack(
        self,
        target
    ):

        raw_damage = (
            self.damage -
            target.armor
        )

        raw_damage = max(
            0,
            raw_damage
        )

        final_damage = (
            raw_damage *
            (1 - target.resist)
        )

        target.health -= (
            final_damage
        )

        return final_damage

    def is_alive(self):

        return (
            self.health > 0
        )
