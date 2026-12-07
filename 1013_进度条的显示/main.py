def print_line(percentage):
    bar_str = f"{int(percentage):>3} %["
    comp_cnt = int(percentage / 10)
    for i in range(10):
        if i < comp_cnt:
            bar_str += "*"
        elif i == comp_cnt:
            bar_str += "->."
        else:
            bar_str += "."
    if int(percentage) == 100:
        bar_str += "->"
    bar_str += "]"
    print(bar_str)

def main():
    n = int(input())
    percentage = 0
    step = 100 / n
    print("------start------")
    while percentage <= 100:
        print_line(percentage)
        percentage += step
    print("------end-----")


if __name__ == '__main__':
    main()
