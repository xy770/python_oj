def main():
    scale = int(input())
    step = 100 // scale
    print("------start------")
    for i, progress in enumerate(range(0, 100 + step, step)):
        star_str = '**' * i + '->' + '..' * (scale - i)
        print(f"{progress:3d} %[{star_str}]")
    
    print("------end-----")

if __name__ == "__main__":
    main()
