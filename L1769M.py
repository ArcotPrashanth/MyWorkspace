# Minimum Number of Operations to Move All Balls to Each Box
class Solution:
    def minOperations(self, boxes: str) -> list[int]:
        size = len(boxes)
        answer = [0] * size
        # min_ops = len(boxes)
        for i in range(size):
            for j in range(size):
                if boxes[j] == "1":
                    answer[i] += abs(i-j)
                    # print(i, j, answer[i])
        return answer
