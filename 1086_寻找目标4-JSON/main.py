import json
import sys


def is_prime(n):
    if n == 2:
        return True
    elif n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def main():
    json_dict = json.load(sys.stdin)
    for elem in json_dict:
        if is_prime(elem["Value"]):
            print(elem["ID"])

if __name__ == '__main__':
    main()
