class SecondLargestElement:
    def arr(self):
        nums = []
        print("Enter Array Size: ")
        n = int(input())
        print(f"Enter {n} elements in the array: ")
        for i in range(0, n):
            nums.append(int(input()))
        largest = nums[0]
        for  i in range(0,n):
            if(nums[i]>largest):
                largest = nums[i]
        SecondLargest = nums[0]
        for i in range(0,n):
            if(nums[i]> SecondLargest and nums[i]<largest):
                SecondLargest = nums[i]

        print("Second Largest Element of the array is", SecondLargest)

sle = SecondLargestElement()
sle.arr()