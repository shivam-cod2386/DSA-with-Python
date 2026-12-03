class CheckPalindromeSttring:
    def rec(self, str, i = 0):
        n = len(str)
        if(i > n/2):
            print("Yes, it is a Palindrome!!")
            return
        if str[i] != str[n-i-1]:
            print("No, it is not a Palindrome!!")
            return
        self.rec(str, i +1)

print("Enter string")
str = input()
obj  = CheckPalindromeSttring()
obj.rec(str)