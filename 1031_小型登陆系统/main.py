def main():
    for _ in range(3):
        user = input()
        pwd = input()
        if user == 'Pile' and pwd == 'MAKIKAWAYI':
            print("SUCCESS")
            return
    print("FAILED")


if __name__ == '__main__':
    main()
