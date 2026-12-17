def main():
    n = int(input())
    nums = [int(input()) for _ in range(n)]
    f = [1, 1]
    for _ in range(max(0, max(nums) - 1)):
        f.append(f[-2] + f[-1])
    for n in nums:
        print(f[n])


if __name__ == '__main__':
    main()
