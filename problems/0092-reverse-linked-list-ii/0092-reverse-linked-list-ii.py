# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head, left, right):
        dummy = ListNode(0, head)
        prev = dummy
        for _ in range(left - 1):
            prev = prev.next
        
        left_node = prev.next        # first node of segment (will become tail)
        curr = left_node
        prev2 = None
        
        for _ in range(right - left + 1):
            nxt = curr.next
            curr.next = prev2
            prev2 = curr
            curr = nxt
        
        # reconnect
        prev.next = prev2            # prefix -> new head of segment
        left_node.next = curr        # tail of segment -> suffix
        
        return dummy.next