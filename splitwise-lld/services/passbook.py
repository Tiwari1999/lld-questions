from models.transaction import Transaction


class Passbook:
    def __init__(self):
        self.passbook = {}

    def add_user_transaction(self, transaction: Transaction):
        """
        :param user:
        :param transaction:
        :return:
        """
        user1_id = transaction.user1.id
        for user1_id in self.passbook:
            """"""
            self.passbook[user1_id].append(transaction)
        # self.passbook[user1_id] = []

