def layers(elem, depth, dest):
    if isinstance(elem, list):
        if depth + 1 > dest:
            return 0
        cnt = 0
        for e in elem:
            cnt += layers(e, depth + 1, dest)
        return cnt
    else:
        if dest == depth:
            return 1
        return 0



def main():
    el = eval(input())
    n = int(input())
    print(layers(el, 0, n))


if __name__ == '__main__':
    main()
