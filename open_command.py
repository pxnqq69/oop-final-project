from command import Command


class OpenCommand(Command):

    def execute(self, args):

        with open(
            args[0],
            "r",
            encoding="utf-8"
        ) as file:

            print(
                file.read()
            )
