class CharacterProfile:

    def __init__(self):

        self.items = []
        self.abilities = []

    def add_item(
        self,
        item
    ):

        self.items.append(
            item
        )

    def add_ability(
        self,
        ability
    ):

        self.abilities.append(
            ability
        )
