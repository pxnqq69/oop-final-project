from abc import ABC
from abc import abstractmethod


class Command(ABC):

    @abstractmethod
    def execute(self, args):
        pass
