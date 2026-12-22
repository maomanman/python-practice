def guessNum():
    """
    程序随机出一个 1–100 的整数，你反复猜，程序每次提示“大了”或“小了”，猜中就结束并报出总共猜了几次。
    :num
    :return:
    """
    import random
    num = random.randint(1, 100)
    count = 0
    while True:
        text = input("请输入你的猜想（1-100）：")
        try:
            num2 = int(text)
            count += 1
        except ValueError:
            print("!!!!!!!!!!非法输入！\n")
            continue

        if num2 == num:
            print("恭喜你！猜对了！")
            return count
        if num2 > 100 or num2 < 0:
            print("请输入1-100的整数！")
        elif num2 > num:
            print("你猜大了！")
        else:
            print("你猜小了！")

if __name__ == "__main__":
    print(f'总共猜了{guessNum()}次！')