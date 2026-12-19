import re


def check(phone_num):
    if len(phone_num) != 11:
        print("Halation - I can't join it!")
        return
    m = re.search(r".{5}$", phone_num)
    assert m is not None
    print(f"6{m.group(0)}")

def main():
    n = int(input())
    phone_nums = [input() for _ in range(n)]
    for phone_num in phone_nums:
        check(phone_num)


if __name__ == '__main__':
    main()
