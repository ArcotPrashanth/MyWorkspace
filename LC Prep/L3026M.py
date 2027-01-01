# Maximum Good Subarray Sum
class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        prefix = 0
        seen = {}
        ans = float('-inf')

        for num in nums:
            if num not in seen:
                seen[num] = prefix
            else:
                seen[num] = min(seen[num], prefix)

            prefix += num

            if num - k in seen:
                ans = max(ans, prefix - seen[num - k])

            if num + k in seen:
                ans = max(ans, prefix - seen[num + k])

        return ans if ans != float('-inf') else 0
