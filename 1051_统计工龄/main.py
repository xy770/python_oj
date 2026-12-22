def main():
    age_dict = {}
    _ = input()
    for k in input().split():
        age_dict[k] = age_dict.get(k, 0) + 1
    for k, v in sorted(age_dict.items(), key=lambda kv: int(kv[0])):
        print(f"{k}:{v}")


if __name__ == '__main__':
    main()
