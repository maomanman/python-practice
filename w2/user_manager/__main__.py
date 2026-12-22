from . import UserManager
import json, tempfile, pathlib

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

    mgr.add("alice", 30, email="a@x.com", vip=True)
    print(mgr.all())
