from fractions import Fraction


def main():
    n1, d1 = map(int, input().split('/'))
    n2, d2 = map(int, input().split('/'))
    result = Fraction(n1, d1) + Fraction(n2, d2)
    print(f"{result.numerator}/{result.denominator}")


if __name__ == '__main__':
    main()
