# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # 1. find the kth node of this group
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next        # fewer than k left → leave as-is

            # 2. boundary (save before reversing)
            group_next = kth.next

            # 3. reverse [group_prev.next ... kth], stopping at group_next
            prev, curr = group_next, group_prev.next
            while curr is not group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # 4. reconnect
            old_head = group_prev.next       # becomes the group's tail
            group_prev.next = kth            # kth is the new head
            group_prev = old_head            # old head is now before the next group