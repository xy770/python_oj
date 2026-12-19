def main():
    zero_cnt = 0
    five_cnt = 0
    n = int(input())
    nums = input().split()
    for n in nums:
        if n == '5':
            five_cnt += 1
        elif n == '0':
            zero_cnt += 1
    if zero_cnt == 0:
        print(-1)
        return
    if five_cnt == 0:
        zero_cnt = 1
    result = '5' * (five_cnt-(five_cnt%9)) + '0' * zero_cnt
    print(result)

if __name__ == '__main__':
    main()
