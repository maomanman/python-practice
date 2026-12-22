def convertTemp(num, unit):
    """
    输入一个摄氏温度 → 输出华氏温度（ F=C×1.8+32），最好能双向转换（给个开关或让用户选方向）
    num : 温度数值
    unit： 温度的单位
    :return: 转换后的温度
    """
    # 摄氏 转 华氏
    if unit == 'C':
        return num * 1.8 + 32
    # 华氏 转 摄氏
    return (num - 32) / 1.8


if __name__ == '__main__':
    while True:
        text = input("请输入温度：")
        try:
            num = float(text)
            break
        except ValueError:
            print("！！！ 输入错误 ！！！")

    while True:
        text = input("请输入单位（C/F）：").upper()
        if text in ["C","F"]:
            unit = text
            break
        print("！！！ 单位输入错误！")

    ret = convertTemp(num, unit)
    if unit == 'C':
        print(f"转换前温度{num}℃，转换后温度{ret:.1f}F")
    else:
        print(f"转换前温度{num}F，转换后温度{ret:.1f}℃")