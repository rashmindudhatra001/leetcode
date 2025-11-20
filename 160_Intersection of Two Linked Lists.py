# Given the heads of two singly linked-lists headA and headB, return the node at which the two lists intersect. If the two linked lists have no intersection at all, return null.

# For example, the following two linked lists begin to intersect at node c1:



class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def getIntersectionNode(self, headA, headB):
        if not headA or not headB:
            return None
        
        p1 = headA
        p2 = headB

        while p1 != p2:
            p1 = p1.next if p1 else headB
            p2 = p2.next if p2 else headA

        return p1

# List A: 4 → 1 → [8 → 4 → 5]
# List B: 5 → 6 → 1 → [8 → 4 → 5]

# Common part
c1 = ListNode(8)
c1.next = ListNode(4)
c1.next.next = ListNode(5)

# List A
headA = ListNode(4)
headA.next = ListNode(1)
headA.next.next = c1

# List B
headB = ListNode(5)
headB.next = ListNode(6)
headB.next.next = ListNode(1)
headB.next.next.next = c1

# Run
obj = Solution()
ans = obj.getIntersectionNode(headA, headB)

print(ans.val if ans else None)
