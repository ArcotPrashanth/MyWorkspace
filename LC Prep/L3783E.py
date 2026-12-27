# Mirror Distance of an Integer
class Solution:
    def mirrorDistance(self, n: int) -> int:
        num = str(n)
        rev = int(num[::-1])
        return abs(n - rev)
