def main():
    num = int(input())
    four_cnt = 0
    seven_cnt = 0
    while num % 4 == 0:
        num //= 4
        four_cnt += 1

    while num % 7 == 0:
        num //= 7
        seven_cnt += 1
    print(f"{four_cnt} {seven_cnt}")

if __name__ == '__main__':
    main()
