import uuid

class User:
    def __init__(self, name, email, mobile):
        """
        :param name:
        :param email:
        :param mobile:
        """
        self.name=name
        self.email=email
        self.mobile=mobile
        self.id = uuid.uuid4()
