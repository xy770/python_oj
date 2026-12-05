def main():
    nums = [int(input()) for _ in range(int(input()))]
    print(f"{sum(nums)} {sum(nums) / len(nums):.5f}")

if __name__ == '__main__':
    main()
