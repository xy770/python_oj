def main():
    occur = {}
    n = int(input())
    nums = [int(input()) for _ in range(n)]
    result = False
    for i, n in enumerate(nums):
        occur[n] = occur.get(n, 0) + 1
        if occur[n] == 2:
            result = True
            print(True)
            print(i + 1)
            break
    if not result:
        print(False)


if __name__ == '__main__':
    main()
