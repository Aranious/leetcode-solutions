class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)
        fast = dummy
        slow = dummy

        for _ in range(n + 1):        # gap of n+1 from dummy
            fast = fast.next

        while fast:                   # move both until fast falls off
            fast = fast.next
            slow = slow.next

        slow.next = slow.next.next    # slow is the predecessor → surgery
        return dummy.next