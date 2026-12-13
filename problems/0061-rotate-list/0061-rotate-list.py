# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head

        # 1. length
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next

        k %= length
        if k == 0:
            return head

        # 2. gap pointers 
        dummy = ListNode(0, head)
        fast = dummy
        slow = dummy

        for _ in range(k):
            fast = fast.next

        while fast.next:          # ← stop at old tail
            fast = fast.next
            slow = slow.next

        # 3. three-line surgery
        new_head = slow.next
        slow.next = None
        fast.next = head
        return new_head