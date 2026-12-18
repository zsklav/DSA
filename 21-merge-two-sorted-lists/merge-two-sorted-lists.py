# Definition for singly-linked list.
# class ListNode:
#     def __init__(self,val=0,next=None):
#         self.val=val
#         self.next=next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        p1=list1
        p2=list2
        newList=ListNode(0)
        curr=newList
        while p1 and p2:
            # print(p1.val)
            # print(p2.val)
            # case 1: if both of the nodes are equal, add anyone of the pointer
            if p1.val==p2.val:
                curr.next=p1
                p1=p1.next
            # case 2: if p1.val>p2.val. add the p2 in the list
            elif p1.val>p2.val:
                curr.next=p2
                p2=p2.next
            # case 3: if p2.val>p1.val. add the p2 in the list
            else:
                curr.next=p1
                p1=p1.next
            curr=curr.next
        if p1:
            curr.next=p1
        if p2:
            curr.next=p2
        return newList.next

