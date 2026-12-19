def main():
    n, a = map(int, input().split())
    result = 0
    for i in range(n):
        result += a * (n - i)
        a*=10
    print(result)

if __name__ == '__main__':
    main()
