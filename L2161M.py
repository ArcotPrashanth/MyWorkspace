# Partition Array According to Given Pivot
class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        left_arr = []
        right_arr = []
        piv_count = 0
        for num in nums:
            if num < pivot:
                left_arr.append(num)
            elif num > pivot:
                right_arr.append(num)
            else:
                piv_count += 1
        nums = left_arr + [pivot] * piv_count + right_arr
        return nums
