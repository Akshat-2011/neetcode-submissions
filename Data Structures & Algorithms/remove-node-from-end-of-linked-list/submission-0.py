# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = head
        length = 0
        while dummy:
            length +=1
            dummy = dummy.next
        index = length -n
        curr_index = 0
        prev = None
        curr = head
        while curr_index != index:
            next_node = curr.next
            prev = curr
            curr = next_node
            curr_index +=1
        if prev is not None:
            prev.next = curr.next
            curr.next = None
            return head
        head = head.next
        return head


        