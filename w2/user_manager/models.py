class User(object):
    def __init__(self, username, age):
        self.username = username
        self.age = age

    def to_dict(self):
        return {'username': self.username, 'age': self.age}

    def __repr__(self):
        return f"User({self.username!r}:{self.age})"
