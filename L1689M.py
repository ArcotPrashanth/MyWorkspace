# Partitioning Into Minimum Number Of Deci-Binary Numbers
class Solution:
    def minPartitions(self, n: str) -> int:
        ans = 0
        n_list = []
        for ch in n:
            n_list.append(int(ch))
        ans = max(n_list)
        return ans

        # n_num = int(n)
        # digits = []
        # max_num = 0
        # for i in range(len(n)):
        #     digits.append(int(n_num % 10))
        #     n_num = n_num/10
        # db_num = max(digits)
        # print(n_num, digits, db_num)
        # return db_num
