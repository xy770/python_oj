import sys


def main():
    nums = [int(line) for line in sys.stdin]
    aver = sum(nums) / len(nums)
    result = 0
    for n in nums:
        result += (n - aver)**2
    result /= len(nums) - 1
    result **= 0.5
    print(f"dev = {result:.2}.")


if __name__ == '__main__':
    main()
