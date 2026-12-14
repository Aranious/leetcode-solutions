# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next:
            # is the next node the start of a run of >= 2 equal values?
            if prev.next.next and prev.next.val == prev.next.next.val:
                val = prev.next.val
                # skip the entire run of `val`
                while prev.next and prev.next.val == val:
                    prev.next = prev.next.next
            else:
                prev = prev.next          # next node is unique → keep it, advance

        return dummy.next