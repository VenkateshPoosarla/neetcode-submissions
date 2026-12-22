# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        tmpA=headA
        tmpB=headB
        
        def size(node: ListNode):
            count=0
            while node:
                node=node.next
                count += 1 
            return count
        
        countA=size(headA)
        countB=size(headB)
        flag=countA>countB

        def move(node:ListNode,count):
            while count>0:
                node=node.next
                count -=1
            return node
        # tmpA=headA
        # tmpB=headB
        if countA>countB:
            tmpA=move(tmpA,countA-countB)
        else:
            tmpB=move(tmpB,countB-countA)

        while tmpA!=tmpB:
            tmpA=tmpA.next
            tmpB=tmpB.next
        return tmpA

        