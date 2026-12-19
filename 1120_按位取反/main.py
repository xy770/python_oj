def main():
    num, bits = map(int, input().split())
    print(2**bits - 1 - num)


if __name__ == '__main__':
    main()
