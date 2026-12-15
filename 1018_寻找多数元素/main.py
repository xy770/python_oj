def main():
    nums = {}
    while True:
        try:
            key = input()
            nums[key] = nums.get(key, 0) + 1
        except EOFError:
            best = 0
            for v in nums.values():
                best = max(best, v)
            print(best)
            return


if __name__ == '__main__':
    main()
