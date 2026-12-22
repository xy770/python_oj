import csv
import sys


def main():
    rows = [row for row in csv.reader(sys.stdin)]
    try:
        target = rows[0].index('target')
    except ValueError:
        print('File is not OK!')
        return
    for r in rows[1:]:
        if r[target] == '1':
            print(','.join(r))


if __name__ == '__main__':
    main()
