# Find the Degree of Each Vertex - Arrays, Graph Theory
class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        degree = []
        for each in matrix:
            degree.append(sum(each))
        print(degree)
        return degree
