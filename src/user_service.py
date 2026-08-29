class UserService:
    def __init__(self, repository):
        self.repository = repository

    def register(self, username):
        self.repository.save(username)
