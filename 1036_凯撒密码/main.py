import re


def main():
    origin = input()
    offset = int(input())

    def repl(m):
        m = m.group(0)
        if 'a' <= m <= 'z':
            return chr((ord(m) - ord('a') + offset) % 26 + ord('a'))
        elif 'A' <= m <= 'Z':
            return chr((ord(m) - ord('A') + offset) % 26 + ord('A'))
        return m

    result = re.sub(r"[a-zA-Z]", repl, origin)
    print(result)

if __name__ == '__main__':
    main()
