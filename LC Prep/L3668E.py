# Restore Finishing Order
class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        friends_order = []
        for o in order:
            if o in friends:
                friends_order.append(o)
        return friends_order
