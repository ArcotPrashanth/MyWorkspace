# Minimum Sum of Four Digit Number After Splitting Digits
class Solution:
    def minimumSum(self, num: int) -> int:
        ans = 0
        num2 = num
        digits = []
        for i in range(0,4):
            digits.append(num2 % 10)
            num2 = num2//10
        digits.sort()
        ans = digits[0]*10+digits[1]*10+digits[2]+digits[3]
        print(digits)
        return ans
