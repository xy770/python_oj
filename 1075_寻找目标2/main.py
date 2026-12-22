import csv
import json
import sys


def main():
    json_list = []
    rows = [ row for row in csv.reader(sys.stdin)]
    head = rows[0]
    if not 'target' in head:
        print('File is not OK!')
        return
    target = head.index('target')
    for row in rows[1:]:
        if row[target] != '1':
            continue
        row_dict = {}
        for k, v in zip(head, row):
            row_dict[k] = v
        json_list.append(row_dict)
    print(json.dumps(json_list, indent=4))

if __name__ == '__main__':
    main()
