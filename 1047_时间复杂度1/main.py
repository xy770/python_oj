import sys


def f(x):
    if x == 1: return 0
    global cnt
    s = x
    for i in range(2, s):
        cnt += 1
        if x % i == 0: return 1
    return 2

def build_pref(n):
    global pref
    global cnt
    cnt = 0
    pref = [0] * (n + 1)
    for i in range(2, n + 1):
        f(i)
        pref[i] = cnt

pref = []
nums = []
for line in sys.stdin:
    line = line.rstrip('\r\n')
    nums.append(int(line))
build_pref(max(nums))
for n in nums:
    print(pref[n])
