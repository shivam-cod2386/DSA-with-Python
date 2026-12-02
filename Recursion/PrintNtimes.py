class PrintNtimes:

    def rec(self, n, count = 1 ):
        if count > n:
            return
        print("Shivam is the best person world has ever seen!!")
    
        self.rec(n, count + 1)
obj = PrintNtimes()
obj.rec(5)
