def get_primes(max):
    composite = [False] * (max + 1)
    primes = []
    for i in range(2, max + 1):
        if not composite[i]:
            primes.append(i)
        for p in primes:
            v = i * p
            if v > max:
                break
            composite[v] = True
            if i % p == 0:
                break
    return primes


def main():
    m = int(input())
    gap = int(input())
    primes = get_primes(m + gap)
    empty = True
    for p in primes:
        if p + gap in primes:
            empty = False
            print(f"{p} {p+gap}")
    if empty:
        print("Empty")


if __name__ == '__main__':
    main()
