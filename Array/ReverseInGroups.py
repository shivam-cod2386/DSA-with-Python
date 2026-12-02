class ReverseInGroups:
    def arr(self, arr, k):
        i = 0
        n = len(arr)

        while i < n :
            left = i
            right = min( i+k-1, n-1)

            while(left < right):
                arr[left], arr[right] = arr[right], arr[left]

                
            i += k
        return arr

arr = [1,2,3,4,5]
k = 3
rig = ReverseInGroups()
print(rig.arr(arr, k))