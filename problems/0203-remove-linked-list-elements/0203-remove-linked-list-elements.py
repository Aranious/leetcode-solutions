# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy
        curr = head

        while curr:
            if curr.val == val:
                prev.next = curr.next      # unlink curr
            else:
                prev = curr                # only advance prev when we keep curr
            curr = curr.next     

        return dummy.next