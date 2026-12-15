def is_prime(n):
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 2, 2):
        if n % i == 0:
            return False
    return True

def main():
    n = 0
    try:
        n = int(input())
    except ValueError:
        print("invalid")
        return
    if n <= 0:
        print("invalid")
    print(is_prime(n))

if __name__ == "__main__":
    main()
