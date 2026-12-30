import math

n, c = input().split()
n = int(n)
for i in range(math.floor(n/2+0.5)):
    print(n * c)
