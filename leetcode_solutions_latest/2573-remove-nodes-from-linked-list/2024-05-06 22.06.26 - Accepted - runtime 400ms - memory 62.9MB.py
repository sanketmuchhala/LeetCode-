# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, n: Optional[ListNode]) -> Optional[ListNode]:
        if n.next:
            q = self.removeNodes(n.next)
            n.next = q
            if n.val < q.val:
                return q

        return n