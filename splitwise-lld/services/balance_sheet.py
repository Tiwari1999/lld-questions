class BalanceSheet:
    def __init__(self):
        self.balance = {}

    def get_user_balance(self, user: str) -> dict:
        """
        :param user:
        :return:
        """
        user_balances = {}
        for (u1, u2), amount in self.balance.items():
            if u1 == user or u2 == user:
                user_balances[(u1, u2)] = amount
        return user_balances

    def get_final_user_balance(self, user: str) -> float:
        """"""
        user_balance = 0
        for (u1, u2), amount in self.balance.items():
            if u1 == user:
                user_balance += amount
            elif u2 == user:
                user_balance -= amount
        return user_balance


    def update_user_balance(self, *,user1: str, user2: str, balance):
        """
        :param *:
        :param user:
        :param balance:
        :return:
        """
        if (user1, user2) not in self.balance:
            self.balance[(user1, user2)] = 0
        self.balance[(user1, user2)] += balance