# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from collections import defaultdict
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = defaultdict(set)
        curr = head
        if curr is None:
            return False
        prev = None
        while curr.next:
            curr_val = curr.val
            if curr_val in seen:
                return True
            else:
                seen[curr_val] = {prev,(curr.next).val}
                prev = curr
                curr = curr.next
        return False
