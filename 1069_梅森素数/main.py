def main():
    r = int(input())
    result = f"{2**r-1}"
    lengh = len(result)
    print(lengh)
    tail = "0" * (500 - lengh) + result[-500:]
    for i in range(0,451,50):
        print(tail[i:i+50])
    print(result[0])


if __name__ == '__main__':
    main()
