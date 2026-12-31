# Kth Distinct String in an Array
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dist = {}
        res = []
        for s in arr:
            dist[s] = dist.get(s,0) + 1
        for key, v in dist.items():
            if v == 1:
                res.append(key)
        if k <= len(res):
            return res[k - 1]
        return ""
        
