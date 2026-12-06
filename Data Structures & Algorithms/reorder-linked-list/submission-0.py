# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow
        head_2 = mid.next
        mid.next = None
        dummy = head_2
        prev = None
        while dummy:
            next_node = dummy.next
            dummy.next = prev
            prev = dummy
            dummy = next_node
        head_2 = prev
        first,second = head,head_2
        while second:
            next1, next2 = first.next,second.next
            first.next = second
            first = next1
            second.next = first
            second = next2
            

            
        