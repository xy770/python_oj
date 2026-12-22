import json


def main():
    json_str = input()
    json_list = json.loads(json_str)
    a, b = map(int, input().split())
    for elem in json_list:
        try:
           v = elem['Value']
           if a <= v <= b:
               print(elem["ID"])
        except ValueError:
            continue

if __name__ == '__main__':
    main()
