# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        less_dummy = ListNode(0)
        greater_dummy = ListNode(0)
        less_tail = less_dummy
        greater_tail = greater_dummy

        curr = head
        while curr:
            if curr.val < x:
                less_tail.next = curr
                less_tail = curr
            else:
                greater_tail.next = curr
                greater_tail = curr
            curr = curr.next

        # connect the two chains
        less_tail.next = greater_dummy.next
        greater_tail.next = None        # ← critical: terminate the tail!

        return less_dummy.next