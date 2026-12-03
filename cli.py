from list_command import ListCommand
from open_command import OpenCommand


class CLI:

    def __init__(self):

        self.commands = {
            "ls": ListCommand(),
            "open": OpenCommand()
        }

    def execute(self):

        while True:

            text = input("> ")

            if text == "exit":
                break

            parts = text.split()

            command = parts[0]

            args = parts[1:]

            if command in self.commands:

                self.commands[
                    command
                ].execute(args)

            else:

                print(
                    "Unknown command"
                )
