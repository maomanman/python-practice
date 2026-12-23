from .models import User
from .decorators import timer
import json


class UserManager(object):
    def __init__(self):
        self.users = []

    @timer
    def add(self, new_user, new_age, **kwargs):
        if isinstance(new_user, str) and isinstance(new_age, int):
            new_user = new_user.strip()
            name_len = len(new_user)
        else:
            return None

        if name_len < 2 or name_len > 20 or new_age < 1 or new_age > 120 or isinstance(new_age, bool):
            return None

        ret = self.find(new_user)
        if ret is not None:
            return None

        user = User(new_user, new_age, **kwargs)
        self.users.append(user)
        return user

    def find(self, username):
        for user in self.users:
            if user.username == username:
                return user
        else:
            return None

    def all(self):
        return [user.to_dict() for user in self.users]

    def remove(self, username):
        ret = self.find(username)
        if ret is None:
            return False
        else:
            self.users.remove(ret)
            return True

    def export(self, path):
        try:
            with open(path, 'w', encoding="utf-8") as f:
                text = json.dumps(self.all())
                f.write(text)
                return len(self.all())
        except FileNotFoundError:
            return None

    def __repr__(self):
        return f"UserManager({self.users})"
