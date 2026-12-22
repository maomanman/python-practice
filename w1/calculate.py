def calculate(num1, num2, opt):
    """
    输入两个数和一个运算符（+ - * /）→ 输出结果；除零要给提示，不能直接报错崩掉。
    :param num1:
    :param num2:
    :param opt:
    :return:
    """
    if opt == '+':
        return num1 + num2
    elif opt == '-':
        return num1 - num2
    elif opt == '*':
        return num1 * num2
    # elif opt == '/':
    if num2 == 0:
        return None
    else:
        return num1 / num2


if '__main__' == __name__:
    while True:
        text = input("请输入第一个数字：")
        try:
            num1 = float(text)
            break
        except ValueError:
            print("！！！请输入正确数字！")

    while True:
        text = input("请输入运算符（+ - * /）：")
        if text in ['+', '-', '*', '/']:
            opt = text
            break
        print("！！！请输入正确运算符！")

    while True:
        text = input("请输入第二个数字：")
        try:
            num2 = float(text)
            break
        except ValueError:
            print("！！！请输入正确数字！")

    ret = calculate(num1, num2, opt)
    if ret is None:
        print("除数不能为0")
    else:
        print(f'{num1} {opt} {num2} = {ret:.2f}')
