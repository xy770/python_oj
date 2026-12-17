def main():
    max = int(input())
    composite = [False] * (max + 1)
    primes = []
    for i in range(2, max + 1):
        if not composite[i]:
            primes.append(i)
        for p in primes:
            v = p * i
            if v > max:
                break
            composite[v] = True
            if i % p == 0:
                break
    print(primes[-2:])


if __name__ == '__main__':
    main()
