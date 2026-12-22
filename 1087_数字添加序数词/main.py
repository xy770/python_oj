import sys


def main():
    def trans(s):
        spec = {'1':'st','2':'nd','3':'rd'}
        suffix = spec.get(s, 'th')
        return s + suffix
    for row in sys.stdin:
        row = row.rstrip("\r\n")
        print(trans(row))

if __name__ == '__main__':
    main()
