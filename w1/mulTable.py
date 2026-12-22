def mulTable(n=9):
    """
    在控制台打印出标准九九乘法表（下三角形状），要求对齐、不乱行。
    :return:
    """
    ret = []
    for i in range(1, n + 1):
        col = []
        for j in range(1, i + 1):
            col.append(f'{j}*{i}={i * j}')
        ret.append(" ".join(col))

    return "\n".join(ret)


if __name__ == "__main__":
    print(mulTable())
