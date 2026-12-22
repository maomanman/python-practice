import json, tempfile, pathlib


class User(object):
    def __init__(self, username, age):
        self.username = username
        self.age = age

    def to_dict(self):
        return {'username': self.username, 'age': self.age}

    def __repr__(self):
        return f"User({self.username!r}:{self.age})"


class UserManager(object):
    def __init__(self):
        self.users = []

    def add(self, new_user, new_age):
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

        user = User(new_user, new_age)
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


if __name__ == "__main__":
    names = [f"u{i}" for i in range(1, 6)]
    mgr = UserManager()

    created = [mgr.add(n, 20) for n in names]
    assert all(u is not None for u in created)
    assert len(mgr.all()) == len(names)  # 期望值由输入长度推导
    assert [d["username"] for d in mgr.all()] == names  # 插入顺序

    assert mgr.add(names[0], 30) is None  # 重名
    assert len(mgr.all()) == len(names)  # 重名没覆盖原记录
    assert mgr.find(names[2]).to_dict()["age"] == 20
    assert mgr.find("nobody") is None

    assert mgr.add("  spaced  ", 30) is not None  # 归一化
    assert mgr.find("spaced") is not None

    before = len(mgr.all())
    for bad_name in ("", "  ", "x", "y" * 21, None):
        assert mgr.add(bad_name, 30) is None, bad_name
    for i, bad_age in enumerate((0, 121, "30", None, True)):
        assert mgr.add(f"bad_age_{i}", bad_age) is None, bad_age
    assert len(mgr.all()) == before

    a, b = UserManager(), UserManager()
    a.add("iso_a", 30)
    assert len(b.all()) == 0  # 实例隔离

    assert mgr.remove(names[0]) is True
    assert mgr.remove(names[0]) is False

    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / "users.json"
        a.remove('iso_a')
        assert a.export(p) == 0

        assert mgr.export(p) == len(mgr.all())  # 由当前数据推导
        assert json.loads(p.read_text(encoding="utf-8")) == mgr.all()
        assert mgr.export(pathlib.Path(tmp) / "no_dir" / "u.json") is None
    print("验收通过", len(mgr.all()), "条")
