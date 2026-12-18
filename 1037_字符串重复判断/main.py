def main():
    strs = eval(input())
    cmp = None
    cmp_list = []
    result = []
    for str in strs:
        if not cmp:
            cmp = str
            cmp_list = list(str)
            result = list(str)
            continue
        for c in cmp_list:
            if not c in str:
                while c in result:
                    result.remove(c)
            else:
                while result.count(c) > str.count(c):
                    result.remove(c)
    result = "".join(sorted(result))
    print(f'"{result}"')


if __name__ == '__main__':
    main()
