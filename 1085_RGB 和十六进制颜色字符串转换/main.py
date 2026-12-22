import re
import sys


def main():
    for s in sys.stdin:
        s = s.rstrip('\r\n')
        if s[0] == '#':
            r = int(s[1:3], 16)
            b = int(s[3:5], 16)
            g = int(s[5:7], 16)
            print(f"rgb({r}, {b}, {g})")
        else:
            m = re.search(r'rgb\((\d+)[\D]*(\d+)[\D]*(\d+)',s)
            assert m is not None
            dex = lambda s: f"{int(s):02X}"
            print(f'#{dex(m.group(1))}{dex(m.group(2))}{dex(m.group(3))}')


if __name__ == '__main__':
    main()
