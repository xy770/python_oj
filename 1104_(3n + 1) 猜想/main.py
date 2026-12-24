def main():
    n = int(input())
    if n == 1:
        print("OK")
        return
    while n != 1:
        if n % 2 == 1:
            n = 3 * n + 1
        else:
            n //= 2
        print(n)

if __name__ == '__main__':
    main()
