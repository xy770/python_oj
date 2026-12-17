def main():
    n = int(input())
    nums = set()
    result = False
    index = []
    for i in range(n):
        line = int(input())
        if line in nums:
            result = True
            index.append(i)
        nums.add(line)
    if result:
        for i in index:
            print(True)
            print(i)
        return
    print(False)


if __name__ == '__main__':
    main()
