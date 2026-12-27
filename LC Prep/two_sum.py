# Problem: Given a list nums and a target, return the indices of two numbers that add up to target. (Example: [2, 7, 11, 15], target 9 -> [0, 1])

def two_sum(nums, target):
    seen = {}  # maps each number we've visited to its index
    for i, num in enumerate(nums):
        # If the number we still need was already seen, we found the pair
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i  # remember this number for future lookups
    return []  # no pair exists

print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
