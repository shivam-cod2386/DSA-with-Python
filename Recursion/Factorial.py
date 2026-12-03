class FactorialofN:
    def fact(self, n):
        if n == 0:
            return 1
        return n * self.fact(n-1)

obj = FactorialofN()
print(obj.fact(6))