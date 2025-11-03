from typing import Dict

from models.user import User


class Transaction:
    def __init__(self, user1: User, payes: Dict[str], description):
        self.user1 = user1
        self.payes = payes
        self.description = description