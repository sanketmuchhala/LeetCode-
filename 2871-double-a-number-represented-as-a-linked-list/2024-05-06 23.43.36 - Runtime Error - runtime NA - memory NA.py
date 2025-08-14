# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# import system as sys

class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        no = ''
        current_node = head
        while(current_node):
            no += str(current_node.val)
            current_node = current_node.next
        no = sys.set_int_max_str_digits((2*int(no)))
        rev = no[::-1]
        rev = list(rev)
        print(rev)
        head = ListNode()
        curr_node = head
        while rev:
            curr_node.val = int(rev.pop())
            if rev:
                curr_node.next = ListNode()
                curr_node = curr_node.next
        return head