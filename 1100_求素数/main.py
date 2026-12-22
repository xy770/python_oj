def is_prime(n):
    if n == 2:
        return True
    elif n % 2 == 0:
        return False
    for i in range(3, n, 2):
        if n % i == 0:
            return False
    return True

def main():
    n = int(input())
    for v in range(n, 4, -1):
        if is_prime(v):
            print(v)
            return

if __name__ == '__main__':
    main()
