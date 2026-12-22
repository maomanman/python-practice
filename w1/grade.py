def grade(score):
    """
    分数段,等级
    90<= - <= 100,A（优秀）
    80<= – < 90,B（良好）
    70<= – < 80,C（中等）
    60 <= – < 70,D（及格）
    0 <= - < 60,E（不及格）

    :param score:分数
    :return: 等级
    """
    if not isinstance(score, (int, float)) or score < 0 or score > 100:
        return None
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "E"

if __name__ == '__main__':
    num = 0
    while True:
        try:
            num = float(input("请输入分数："))
        except ValueError:
            print("!!!!!!!!! 输入异常，请输入0-100的数")
            continue
        ret = grade(num)
        if ret is not None:
            print(f"你的成绩等级是:{ret}")
            break
        else:
            print("!!!!!!!!! 输入异常，请输入0-100的数")