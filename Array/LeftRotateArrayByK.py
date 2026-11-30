class LeftRotateArrayByK:
  def arr(self):
    nums = []
    print("Enter array size: ")
    n = int(input())
    print(f"Enter {n} elements in the array: ")
    for i in range(0, n):
      nums.append(int(input()))
    print("Enter the value of k: ")
    k = int(input())
    if n == 0:
      print("The new rotated array will be: ")
      return
    k = k % n
    temp = nums[k:] + nums[:k]
      
    print("The new rotated array will be: ")
    for val in temp:
      print(val, end = " ")

lrak = LeftRotateArrayByK()
lrak.arr()