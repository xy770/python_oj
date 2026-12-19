import re


def repl(into):
    into = into.group(0)
    if 3 < len(into) <= 9:
        return '9'
    elif 9 < len(into):
        return '27'
    return into

def main():
    sen = input()
    result = re.sub(r"[6]+", repl, sen)
    print(result)


if __name__ == '__main__':
    main()
