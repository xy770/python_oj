def main():
    input_str = input()
    try:
        num = int(input_str[:-1])
    except ValueError:
        print("Error!")
        return
    if(input_str[-1].upper() == 'R'):
        print(f"{int(num/6)}D")
    elif(input_str[-1].upper() == 'D'):
        print(f"{int(num*6)}R")
    else:
        print("Error!")


if __name__ == '__main__':
    main()
