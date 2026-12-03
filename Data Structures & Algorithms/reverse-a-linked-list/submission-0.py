# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return head
        if head.next == None:
            return head
        cur = head.next
        prev = head
        head.next = None
        while cur.next != None:
            n = cur.next
            cur.next = prev
            prev = cur
            cur = n
        cur.next = prev
        return cur



        
        
        