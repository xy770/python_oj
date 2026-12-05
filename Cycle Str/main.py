import sys

str = input()
p1 = 0
p2 = len(str) - 1

while p1 < p2:
    if str[p1] != str[p2]:
        print(False)
        sys.exit()
    p1 += 1
    p2 -= 1

print(True)
