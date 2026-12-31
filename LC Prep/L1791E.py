# Find Center of Star Graph
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first = edges[0]
        sec = edges[1]
        if first[0] in sec:
            return first[0]
        return first[1]

        # counts = {}
        # center = 0
        # for node in edges:
        #     counts[node[0]] = counts.get(node[0],0) + 1
        #     counts[node[1]] = counts.get(node[1],0) + 1
        # max_v = max(counts.values())
        # for k, v in counts.items():
        #     if v == max_v:
        #         center = k
        # return center
