from typing import List

from models.transaction import Transaction
from models.user import User
from services.balance_sheet import BalanceSheet
from services.passbook import Passbook
from services.split_cateogy import SplitCategory


class ExpenseService:
    def __init__(self):
        self.passbook = Passbook()
        self.balance_sheet = BalanceSheet()

    def add_expense(self, user: User, amount: float, payees: List[User], split_category: SplitCategory, *args):
        splits = split_category.calculate_split(amount, payees, args)
        """
        {
            'user1': amount1,
            'user2': amount2
        }
        """
        for user_owed, amount in splits.items():
            self.balance_sheet.update_user_balance(user1=user, user2=user_owed, balance=amount)
            transaction = Transaction(user)


