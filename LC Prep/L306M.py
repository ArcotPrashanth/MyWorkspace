# Additive Number
class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        size = len(num)

        for i in range(1, size):
            for j in range(i + 1, size):
                if num[0] == '0' and i > 1: break
                if num[i] == '0' and j > i + 1: break 
                # if n - j < max(i, j - i): break

                num1 = int(num[:i])
                num2 = int(num[i:j])
                k = j
                while k < size:
                    num3 = num1 + num2
                    exp = str(num3)
                    if num.startswith(exp, k):
                        k += len(exp)
                        num1, num2 = num2, num3
                    else: break
                if k == size: return True
        return False
