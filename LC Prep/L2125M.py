# Number of Laser Beams in a Bank
class Solution:
    def numberOfBeams(self, bank: list[str]) -> int:
        res = 0
        prev = 0
        for row in bank:
            sec_dev = row.count('1')
            if sec_dev > 0:
                res += sec_dev * prev
                prev = sec_dev
        return res
