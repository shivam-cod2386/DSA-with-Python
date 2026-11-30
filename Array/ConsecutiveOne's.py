class ConsecutiveOnes:
    def arr(self):
        nums = []
        print("Enter binary array size: ")
        n = int(input())
        print(f"Enter {n} binary elements of this array: ")
        for i in range(0, n):
          nums.append(int(input()))
        count = 0
        max_count = 0
        for i in range(0,n):
            if(nums[i] == 1):
                count += 1
            else:
                count = 0

            max_count = max(max_count, count)

        print("The maximum number of consecutive ones will be: ", max_count)

co = ConsecutiveOnes()
co.arr()