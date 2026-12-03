class LinearSum:
    def rec(self, i, sum = 0):
        if(i == 0):
            print(sum)
            return
        self.rec(i-1, sum + i )
        

obj = LinearSum()
obj.rec(10)