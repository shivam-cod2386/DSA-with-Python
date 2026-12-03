class ReverseArray:
    def rec(self, arr, i=0, j=None):
        if j is None:
            j = len(arr) - 1
        if i >= j:
            print(arr)
            return
        arr[i], arr[j] = arr[j], arr[i]
        self.rec(arr, i + 1, j - 1)
arr  = []
print("Ener array size: ")
n = int(input())
print(f"Enter {n} elements in the array")
for i in range(0, n):
    arr.append(int((input())))
obj = ReverseArray()
obj.rec(arr)
