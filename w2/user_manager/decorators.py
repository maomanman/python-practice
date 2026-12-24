import time
import functools


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        ret = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} 用时:{end - start:.4f}s")
        return ret

    return wrapper


def retry(times=3, delay=0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if i < times - 1:
                        print(f"第{i + 1}次失败，即将重试！")
                        time.sleep(delay)
                    else:
                        raise

        return wrapper

    return decorator


if __name__ == '__main__':
    # ---- 计时：透传 + 元信息 + 异常 ----
    @timer
    def add(a, b):
        time.sleep(0.1)
        return a + b


    assert add(1, 2) == 3  # 1 返回值透传
    assert add.__name__ == "add"  # 3 元信息保留


    @timer
    def boom():
        time.sleep(0.1)
        raise ValueError("原始异常")


    try:
        boom()
        assert False, "异常被装饰器吞掉了"
    except ValueError as e:
        assert str(e) == "原始异常"  # 2 异常原样穿透

    # ---- 重试：次数语义 + 异常传播 ----
    calls = []


    def build_flaky(n_fail):
        calls.clear()

        @retry(times=5, delay=0)
        def f():
            calls.append(1)
            if len(calls) <= n_fail:
                raise ValueError(f"fail {len(calls)}")
            return "ok"

        return f


    f = build_flaky(3)  # 前 3 次失败，第 4 次成功
    assert f() == "ok"
    assert len(calls) == 3 + 1  # 由 n_fail 推导：失败数 + 成功那次

    f = build_flaky(10)  # 永远失败
    try:
        f()
        assert False, "5 次全失败后应该抛异常"
    except ValueError as e:
        assert str(e) == "fail 5"  # 抛的是最后一次的异常，不是第一次
    assert len(calls) == 5  # times=5 是总次数，不多不少
