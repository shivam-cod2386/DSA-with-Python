class PrintLinearly1toN:
    def rec(self, n, count = 1):
        if count > n:
            return

        else:
            print(count, end = " ")
            self.rec(n, count + 1)

      # BY BACKTRACKING
    def rec(self, n, count=None):
          if count is None:
              count = n
          if count < 1:
                    return
          self.rec(n,count - 1)
          print(count)
obj = PrintLinearly1toN()
obj.rec(10)  

          
