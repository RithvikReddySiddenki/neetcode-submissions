# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = head
        slow = head
        while fast != None and slow != None:
            fast = fast.next
            if fast == None:
                return False
            fast = fast.next
            slow = slow.next
            if fast != None and fast.val == slow.val:
                return True
        return False
        