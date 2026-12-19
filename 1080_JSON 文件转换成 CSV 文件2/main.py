import json
import sys


def main():
    json_dict = json.load(sys.stdin)
    header = []
    for elem in json_dict:
        if header == []:
            header = [v for v in elem]
            print(','.join(header))
        values = [elem[key] for key in header]
        print(','.join(values))


if __name__ == '__main__':
    main()

