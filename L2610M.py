# Convert an Array Into a 2D Array With Conditions
class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        count = {}
        ans = []
        for num in nums:
            if num not in count:
                count[num] = 0
            idx = count[num]
            if idx == len(ans):
                ans.append([])
            ans[idx].append(num)
            count[num] += 1
        return ans
