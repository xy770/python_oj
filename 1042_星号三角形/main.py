def main():
    n = int(input())
    for i in range(1, n + 1, 2):
        print(str.center("*" * i, n))


if __name__ == '__main__':
    main()
