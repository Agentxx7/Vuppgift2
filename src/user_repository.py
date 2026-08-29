class UserRepository:
    def __init__(self):
        self.users = []

    def save(self, username):
        self.users.append(username)

    def exists(self, username):
        return username in self.users
