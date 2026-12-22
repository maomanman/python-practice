def testScore(score):
    """
    功能：手输几个学生成绩（或写死在 list 里）→ 统计平均分、最高分 →
    按分数段分级 → 结果打印并写入 txt 文件 → 输入非法时捕获报错

    """

    average = sum(score.values()) / len(score)
    maxScore = max(score.values())

    report = []
    report.append(f"平均分:{str(average)}")
    report.append(f"最高分:{str(maxScore)}")
    for i, j in score.items():
        st = ''
        if j < 60:
            st = "".join([str(j), ":不合格"])
        elif 60 <= j < 80:
            st = "".join([str(j), ":良好"])
        elif 80 <= j < 100:
            st = "".join([str(j), ":优秀"])
        report.append(st)
    txt = "\n".join(report)
    with open("score.txt", "w", encoding="utf-8") as f:
        f.write(txt)

    return txt


if __name__ == '__main__':
    score = {}
    print("请输入学生成绩（0-100）（按任意字母结束）：")
    i = 0
    while True:
        a = input()
        try:
            if float(a) > 100 or float(a) < 0:
                print("输入错误，请重新输入！")
                continue
            else:
                score[i] = float(a)
                i += 1
        except  ValueError:
            print("输入结束！")
            break

    print(testScore(score))
