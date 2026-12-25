# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        fast,slow=head,head
        self.temp=[]
        while fast and fast.next:
            self.temp.append(slow.val)
            fast=fast.next.next
            slow=slow.next
        max_sum=0
        while slow:
            max_sum=max(max_sum,self.temp.pop()+slow.val)
            slow=slow.next
        return max_sum