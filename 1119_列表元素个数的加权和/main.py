def main():
    def w_sum(nums, depth):
        result = 0
        if isinstance(nums,list):
            for elem in nums:
                result += w_sum(elem, depth + 1)
        else:
            result += depth
        return result
    nums = eval(input())
    print(w_sum(nums, 0))

if __name__ == '__main__':
    main()
