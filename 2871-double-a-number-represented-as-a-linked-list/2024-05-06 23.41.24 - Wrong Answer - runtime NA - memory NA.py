# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        # Reverse the input list to make processing easier (least significant digit first)
        prev = None
        current = head
        while current:
            next_temp = current.next
            current.next = prev
            prev = current
            current = next_temp
        
        # Now prev is the new head after reversing
        head = prev
        current = head
        carry = 0

        # Process each node and handle carries
        while current:
            doubled_value = 2 * current.val + carry
            current.val = doubled_value % 10
            carry = doubled_value // 10

            # Move to next node
            if not current.next and carry > 0:
                # If at the end, append new node for remaining carry
                current.next = ListNode(carry)
                carry = 0
            current = current.next

        # Reverse the list again to restore original order
        prev = None
        current = head
        while current:
            next_temp = current.next
            current.next = prev
            prev = current
            current = next_temp

        return prev
