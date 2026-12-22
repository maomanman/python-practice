class User(object):
    def __init__(self, username, age, **kwargs):
        self.username = username
        self.age = age
        self.kwargs = kwargs

    def to_dict(self):
        return {'username': self.username, 'age': self.age, **self.kwargs}

    def __repr__(self):
        return f"User({self.username!r}:{self.age}) {self.kwargs}"
