def total(price: int, quantity: int) -> int:
    # breakpoint()
    total = price * quantity
    return total


def add(a: int, b: int) -> int:
    res = a + b
    return res


def sqaures():
    nums = []
    for num in range(100000):
        res = num * num
        nums.append(res)
    return nums


def main():
    print(total(100, 5))
    print(add(2, 3))
    print(sqaures())


if __name__ == "__main__":
    main()
