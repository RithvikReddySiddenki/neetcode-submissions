# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast = head
        slow = head
        while fast != None and fast.next != None:
            fast = fast.next.next
            slow = slow.next
        
        s = slow.next
        slow.next = None
        cur = None
        while s != None:
            n = s.next
            s.next = cur
            cur = s
            s = n
        s = head
        while cur != None:
            n = s.next
            s.next = cur
            t = cur.next
            cur.next = n
            s = n
            cur = t


        
            
