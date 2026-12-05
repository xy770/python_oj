def main():
    try:
        grade = int(input())
    except TypeError:
        print("Error!")

    if 90 <= grade <= 100:
        print("A")
    elif 80 <= grade <= 89:
        print("B")
    elif 70 <= grade <= 79:
        print("C")
    elif 60 <= grade <= 69:
        print("D")
    elif 0 <= grade <= 59:
        print("F")
    else:
        print("Error!")
    
if __name__ == "__main__":
    main()
