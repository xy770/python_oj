import math
import sys


def f(x):
    if x == 1: return 0
    global cnt
    s = int(math.sqrt(x))
    for i in range(2, s + 1):
        cnt += 1
        if x % i == 0: return 1
    return 2

if __name__ == '__main__':
    nums = []
    for line in sys.stdin:
        nums.append(int(line))
    pref = [0] * (max(nums) + 1)
    cnt = 0
    for i in range(1, max(nums) + 1):
        f(i)
        pref[i] = cnt
    for n in nums:
        print(pref[n])
