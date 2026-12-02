class ReturnAlternates:
    def arr(self):
        arr = []
        print("Enter the size of array: ")
        n = int(input())
        print(f"Enter {n} elements in the array")
        for i in range(n):
            arr.append(int(input()))
        lst = []
        for i in range(0, n):
            if(i % 2 == 0):
                lst.append(arr[i])

        return lst

ra = ReturnAlternates()
print(ra.arr())