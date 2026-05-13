from database import Database

class Controller:
    def __init__(self):
        self.db = Database()

    def get_users(self):
        return self.db.fetch_all()

    def add_user(self, name, age, email):
        self.db.insert(name, age, email)

    def update_user(self, id, name, age, email):
        self.db.update(id, name, age, email)

    def delete_user(self, id):
        self.db.delete(id)