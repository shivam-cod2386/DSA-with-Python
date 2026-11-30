class LeftRotateArray:
  def arr(self):
    nums = []
    print("Enter array size: ")
    n = int(input())
    print(f"Enter {n} elements in the array: ")
    for i in range(0, n):
      nums.append(int(input()))

    for i in range(0, n):
      if(i>0):
        temp = nums[i]
        nums[i] = nums[i-1]
        nums[i-1] = temp
    print("The new rotated array will be: ")
    for val in nums:
      print( val, end = " ")

lra = LeftRotateArray()
lra.arr()