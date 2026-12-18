import random


def main():
    cnt = int(input())
    hit = 0
    seed = int(input())
    random.seed(seed)
    for _ in range(cnt):
        x = random.random()
        y = random.random()
        if x * x + y * y <= 1:
            hit += 1
    print(f"{hit/cnt*4:.6f}")
        

if __name__ == '__main__':
    main()
