import math


def main():
    _ = input()
    cls_list = map(int, input().split())
    c_num = 0;
    for n in cls_list:
        c_num += math.ceil(n / 10)
    print(c_num)


if __name__ == '__main__':
    main()
