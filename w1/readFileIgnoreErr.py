"""
    任务:写一个脚本读入接口日志文件 logs.txt，统计状态码分布和平均响应时间。文件里故意混有坏行——脚本必须跳过坏行、继续处理，不能整体崩掉。
    日志格式（每行 4 段，逗号分隔）:时间戳,接口路径,状态码,耗时ms
"""


def read_log(filename):
    """
    打开日志文件，返回文件句柄，错误返回none
    :param filename:
    :return: list
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            ret = f.readlines()
            return ret
    except FileNotFoundError:
        return None


def parse_line(line):
    """
    日志格式（每行 4 段，逗号分隔）:时间戳,接口路径,状态码,耗时ms
    分析一行文件，返回一行的接口路径 状态码 和 耗时，错误返回none
    :param line:
    :return:path code cost
    """
    if not line.strip():
        return None
    else:
        ret = line.split(',')
        if len(ret) != 4:

            return None
        else:
            return ret[1], ret[2], ret[3]


def statistics(filename):
    """
    分析整个日志文件
    读出日志
    分析每一行
    统计状态码 时间 和接口路径
    :param filename: 日志文件路径带名称
    :return:
    """

    codes = {}
    totaltime = 0
    skip = 0
    paths = {}
    totalLine = 0

    logs = read_log(filename)
    # 日志文件不存在 退出
    if logs is None:
        return None

    # 分析每一行日志
    for line in logs:
        item = parse_line(line)
        if item is not None:
            try:
                code = int(item[1])
                cost = int(item[2])
                totalLine += 1
            except ValueError:
                skip += 1
                continue
            # 获取 接口路径 状态码 和耗时
            if code in codes:
                codes[code] += 1
            else:
                codes[code] = 1
            totaltime += cost
            if item[0] in paths:
                paths[item[0]] += 1
            else:
                paths[item[0]] = 1

        else:
            skip += 1
            continue

    return codes, totaltime, skip, paths, totalLine


def report(filename):
    """

    :param filename: 日志文件
    :return:
    """
    ret = statistics(filename)
    if ret is None:
        print(f"日志文件不存在:{filename}")
        return None

    lines = ret[4]
    codes = sorted(ret[0].items(), key=lambda item: item[1], reverse=True)
    totaltime = ret[1]
    skipped = ret[2]
    paths = sorted(ret[3].items(), key=lambda item: item[1], reverse=True)

    if lines == 0:
        print(f"有效行数:0 ；无效行数: {skipped}")
        return None

    text = []
    text.append("==== 日志统计报告 ====\n")
    text.append(f"有效行数:{lines}，跳过:{skipped}\n")
    text.append("状态码分布:\n")

    code_str = []
    for code in codes:
        code_str.append(f"\t{code[0]}: {code[1]} 次\n")
    text.append("".join(code_str))

    text.append(f"平均耗时:{totaltime / lines:.1f} ms\n")
    text.append("接口调用次数:\n")

    path_str = []
    for path in paths:
        path_str.append(f"\t{path[0]}: {path[1]} 次\n")
    text.append("".join(path_str))

    return text

if __name__ == '__main__':

    name = 'log.txt'
    text = report(name)
    if text is not None:
        print("".join(text))
        with open('report.txt', 'w', encoding='utf-8') as f:
            f.write("".join(text))
