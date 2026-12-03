class ReverseArray:
    def rec(self, arr, i=0, j=None):
        if j is None:
            j = len(arr) - 1
        if i >= j:
            print(arr)
            return
        arr[i], arr[j] = arr[j], arr[i]
        self.rec(arr, i + 1, j - 1)

arr = [4,9,1,6,22]
obj = ReverseArray()
obj.rec(arr)
