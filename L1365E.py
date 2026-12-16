# How Many Numbers Are Smaller Than the Current Number
class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        count_list = []
        for num in nums:
            count = 0
            for i in range(len(nums)):
                if nums[i] < num:
                    count += 1
            count_list.append(count)
        return count_list
