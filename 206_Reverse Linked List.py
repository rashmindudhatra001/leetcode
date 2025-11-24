# Given the head of a singly linked list, reverse the list, and return the reversed list.

class Solution:
    def reverseList(self, head):
        prev = None
        curr = head

        while curr:
            nxt = curr.next      # store next node
            curr.next = prev     # reverse pointer
            prev = curr          # move prev
            curr = nxt           # move curr

        return prev              # new head


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# create linked list: 1 -> 2 -> 3 -> None
head = ListNode(1, ListNode(2, ListNode(3)))

obj = Solution()
new_head = obj.reverseList(head)

# print reversed list
while new_head:
    print(new_head.val)
    new_head = new_head.next
 