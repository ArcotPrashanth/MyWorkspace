# Strictly Palindromic Number
class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:
        return false

        # for i in range(2, n-1):
        #     new = n
        #     digits = ''
        #     while new > 0:
        #         digits = str(new % i) + digits
        #         new = new // i
        #     print(digits)
        #     if digits != digits[::-1]:
        #         return False
        # return True
