from abc import abstractmethod
from typing import List

from models.user import User


class SplitCategory:
    @abstractmethod
    def calculate_split(self, amount: float, payees: List[User], *args, **kwargs):
        pass

class EqualSplitCategory(SplitCategory):
    def calculate_split(self, amount: float, payees: List[User], *args, **kwargs):
        """"""

class ExactSplitCategory(SplitCategory):
    def calculate_split(self, amount: float, payees: List[User], *args, **kwargs):
        """"""

class PercentageSplitCategory(SplitCategory):
    def calculate_split(self, amount: float, payees: List[User], *args, **kwargs):
        """"""
