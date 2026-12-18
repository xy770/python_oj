import re


def is_safe(pwd) -> bool:
    satisfy_cnt = 0
    if not 8 <= len(pwd) <= 16:
        return False
    if re.search(r"[A-Z]", pwd):
        satisfy_cnt += 1
    if re.search(r"[a-z]", pwd):
        satisfy_cnt += 1
    if re.search(r"[0-9]", pwd):
        satisfy_cnt += 1
    if re.search(r"[~!@#$%^]", pwd):
        satisfy_cnt += 1
    return satisfy_cnt >= 3

def main():
    cnt = int(input())
    pwds = [input() for _ in range(cnt)]
    for pwd in pwds:
        if is_safe(pwd):
            print("YES") 
        else:
            print("NO")


if __name__ == '__main__':
    main()
