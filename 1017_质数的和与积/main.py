primes = []
composite = [False] * 10001
for i in range(2, 10000):
    if not composite[i]:
        primes.append(i)

    for p in primes:
        v = p * i
        if v > 10000:
            break
        composite[v] = True
        if i % p == 0:
            break

n = int(input())
lv = n // 2
rv = n - lv
while lv not in primes or rv not in primes:
    lv -= 1
    rv += 1

print(lv * rv)
