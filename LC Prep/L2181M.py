# Merge Nodes in Between Zeros

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        if not head.next:
            return None
        
        ptr = head.next
        sum_nodes = 0
        while ptr.val != 0:
            sum_nodes += ptr.val
            ptr = ptr.next

        head.next.val = sum_nodes
        head.next.next = self.mergeNodes(ptr)
        return head.next
