import json
import sys


def main():
    keys = input().split(',')
    json_obj = []
    for line in sys.stdin:
        line = line.replace('\n','')
        line = line.split(',')
        d = {}
        for k, v in zip(keys, line):
            d[k] = v
        json_obj.append(d)
    out = json.dumps(json_obj, indent=4, sort_keys=True)
    print(out)


if __name__ == '__main__':
    main()
