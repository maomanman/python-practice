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


if __name__ == '__main__':
    @timer
    def add(a, b):
        time.sleep(0.1)
        return a + b


    assert add(1, 2) == 3
    assert add.__name__ == "add"


    @timer
    def boom():
        time.sleep(0.1)
        raise ValueError("原始异常")


    try:
        boom()
        assert False
    except ValueError as e:
        assert str(e) == "原始异常"
    print("timer 验收通过")
