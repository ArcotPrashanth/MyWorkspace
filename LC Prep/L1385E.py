from bisect import bisect_left

class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        
        far = 0

        # using is_far flag and if any value of arr2 is closer than d, count arr1 value as far
        # for a1 in arr1:
        #     is_far = True
        #     for a2 in arr2:
        #         if abs( a1 - a2) <= d:
        #             is_far = False
        #             break
        #     if is_far:
        #         far += 1

        # using sorted arr2 and bisect_left from binary search
        sorted_arr2 = sorted(arr2)
        for a1 in arr1:
            # bisect_left gives a fitting index 'ind' if were to insert a1 into sorted arr2
            ind = bisect_left(sorted_arr2, a1)
            # check if item just left of ind is far or not, since it is left-closest to ind
            left_far = ind == 0 or a1 - sorted_arr2[ind - 1] > d
            # check if item just right of ind is far or not, since it is right-closest to ind
            right_far = ind == len(sorted_arr2) or sorted_arr2[ind] - a1 > d

            if left_far and right_far:
                far += 1
        return far
