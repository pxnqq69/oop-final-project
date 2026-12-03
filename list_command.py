import os

from command import Command


class ListCommand(Command):

    def execute(self, args):

        for item in os.listdir():
            print(item)
