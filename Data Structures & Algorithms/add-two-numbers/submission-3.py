# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry_over = 0
        cur = ListNode(0)
        head = cur
        while l1 != None or l2 != None or carry_over == 1:
            n = ListNode(0)
            if l1 == None:
                first = 0
            else:
                first = l1.val
            if l2 == None:
                second = 0
            else:
                second = l2.val
            v = first + second + carry_over
            if v >= 10:
                n.val = v % 10
                carry_over = 1
            else:
                n.val = v
                carry_over = 0
            cur.next = n
            if l1 != None:
                l1 = l1.next
            if l2 != None:
                l2 = l2.next
            cur = cur.next
        return head.next
            
        