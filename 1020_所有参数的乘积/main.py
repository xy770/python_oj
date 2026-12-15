def parse_num(x):
    try:
        return int(x)
    except ValueError:
        try:
            return float(x)
        except ValueError:
            raise ValueError

def main():
    args = input()[6:-1]
    nums = []
    args = args.split(',')
    for i, arg in enumerate(args):
        try:
            nums.append(parse_num(arg))
        except ValueError:
            print(f"Invalid arg {i+1}")
            return
    
    ret = 1
    for n in nums:
        ret *= n
    print(ret)


if __name__ == '__main__':
    main()
