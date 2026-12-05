import math


def main():
    n = int(input())
    nums = [math.factorial(x) for x in range(1, n + 1)]
    print(sum(nums))

if __name__ == '__main__':
    main()
