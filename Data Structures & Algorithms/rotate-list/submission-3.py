# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        tmp=head
        if k==0 or not tmp or not tmp.next:
            return head

        count=0
        while tmp.next:
            tmp=tmp.next
            count+=1

        length = count + 1
        k %= length
        if k == 0:
            return head

        tmp.next = head
        steps = length - k
        for _ in range(steps):
            tmp = tmp.next

        new_head=tmp.next
        tmp.next=None
        return new_head

