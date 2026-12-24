import os


def scan_files(path):
    """
    筛选指定目录下的文件，子目录跳过
    """
    if not os.path.isdir(path):
        raise NotADirectoryError(f'{path} is not exist')

    for file in os.listdir(path):
        if os.path.isfile(os.path.join(path, file)):
            yield os.path.join(path, file)


def organize(path, dry_run=True):
    """
    整理path路径下的文件：
    *.jpg -> ./images
    *.png -> ./images
    *.pdf -> ./docs
    *.mp4 -> ./videos

    """
    CATEGORY = {'.jpg': 'images', '.png': 'images', '.pdf': 'docs', '.mp4': 'videos'}
    moved = 0
    skipped = 0
    conflict = 0

    for path_file in scan_files(path):
        ext = os.path.splitext(path_file)[1]
        if ext not in CATEGORY:
            skipped += 1
            continue

        dirname = os.path.join(path, CATEGORY[ext])

        # 判断是否有同名文件
        filename = os.path.basename(path_file)
        if os.path.exists(os.path.join(dirname, filename)):
            conflict += 1
        elif dry_run:
            print(f"将文件 {path_file} 移动至目录 {dirname}")
            moved += 1
        else:
            if not os.path.exists(dirname):
                os.makedirs(dirname)

            os.rename(path_file, os.path.join(dirname, filename))
            moved += 1

    return {"moved": moved, "skipped": skipped, "conflict": conflict}


if __name__ == "__main__":
    import tempfile, pathlib

    with tempfile.TemporaryDirectory() as tmp:  # 测试环境自建自清，不碰真实下载目录
        tmp = pathlib.Path(tmp)
        for name in ("a.jpg", "b.png", "c.pdf", "d.mp4", "e.xyz"):
            (tmp / name).write_text("x", encoding="utf-8")

        g = scan_files(str(tmp))
        assert str(next(g)).endswith("a.jpg"), "生成器能逐个产出"  # 惰性：next 一个出
        assert len(list(g)) == 4, "剩下4个（生成器没被提前耗尽）"  # next 后继续 for 消费

        try:
            next(scan_files("path"))
            assert False
        except NotADirectoryError as e:
            assert str(e) == 'path is not exist'

        # --- 周末档追加 ---
        # dry_run=True：文件一个没动
        report = organize(str(tmp), dry_run=True)
        before = sorted(p.name for p in tmp.iterdir())
        assert report['moved'] == 4, report
        assert report['skipped'] == 1, report
        assert sorted(p.name for p in tmp.iterdir()) == before, "dry_run 不许动文件"
        # 真跑：归类移动 + 未归类文件原地不动
        report = organize(str(tmp), dry_run=False)
        assert report['moved'] == 4, report
        assert (tmp / "images" / "a.jpg").exists()
        assert (tmp / "e.xyz").exists(), "未归类文件不动"
