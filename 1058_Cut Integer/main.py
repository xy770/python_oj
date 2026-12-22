def check():
    nums = input()
    a = int(nums[:len(nums)//2])
    b = int(nums[len(nums)//2:])
    nums = int(nums)
    if a * b == 0:
        print("No")
        return
    if nums % (a * b) == 0:
        print("Yes")
        return
    print("No")

def main():
    n = int(input())
    for _ in range(n):
        check()


if __name__ == '__main__':
    main()
