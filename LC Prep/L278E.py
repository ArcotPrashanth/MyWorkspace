# First Bad Version

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = first = n
        while left <= right:
            ver = (left + right) // 2
            if isBadVersion(ver):
                first = ver
                right = ver - 1
            else:
                left = ver + 1
        return first

        # for ver in range(1, n + 1):
        #     if isBadVersion(ver):
        #         return ver
