def receipt(prices, discount=0.9, vip=None):
    """
    题目：写一个“订单小票计算器” receipt(prices, discount=0.9, vip=None)——比单纯两数相加更有业务味，练的点一样：

    prices：商品价格列表，如 [39.9, 25.0, 12.5]
    discount：折扣，默认 9 折（默认参数是本题考点一）
    vip：VIP 等级（'gold' 再 95 折，其他不打折——None 当哨兵值，考点二）
    返回 dict：{"total": 应付金额, "count": 件数, "saved": 省了多少}
    :param prices:
    :param discount:
    :param vip:
    :return:
    """
    ret = {}
    ret['count'] = len(prices)
    pre_total = sum(prices)

    if vip == 'gold':
        total = pre_total * discount * 0.95
    else:
        total = pre_total * discount

    ret['total'] = round(total, 1)
    ret['saved'] = round(pre_total - total, 1)

    return ret


if __name__ == '__main__':
    print(f"普通用户的价格：{receipt([39.9, 25.0, 12.5])}")
    print(f"VIP用户的价格：{receipt([39.9, 25.0, 12.5], vip='gold')}")
