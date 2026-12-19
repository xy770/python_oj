map_num_k = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36"]
map_num_v = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"] 
map_num = {}

def init_map():
    for k, v in zip(map_num_k, map_num_v):
        map_num[k] = v

def main():
    num, k = map(int, input().split())
    h = 0
    while k**h < num:
        h += 1
    h -= 1
    lefted = num
    result = ''
    while h >= 0:
        cur_dig = 0
        single = k**h
        for cnt in range(k):
            if lefted - cnt * single >= 0:
                cur_dig = cnt
            else:
                break
        lefted -= cur_dig * single
        result += map_num[str(cur_dig)]
        h -= 1
    print(result)

if __name__ == '__main__':
    init_map()
    main()
