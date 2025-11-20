# Given the head of a sorted linked list, delete all duplicates such that each element appears only once. Return the linked list sorted as well.

# Linked list node class
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Solution class
class Solution:
    def deleteDuplicates(self, head):
        current = head
        
        while current and current.next:
            if current.val == current.next.val:    # duplicate found
                current.next = current.next.next   # skip duplicate
            else:
                current = current.next
        
        return head




# convert python list → linked list
def build_list(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for x in arr[1:]:
        curr.next = ListNode(x)
        curr = curr.next
    return head

# print linked list
def print_list(head):
    while head:
        print(head.val, end=" ")
        head = head.next
    print()




nums = [1, 1, 2, 3, 3]
head = build_list(nums)

obj = Solution()
new_head = obj.deleteDuplicates(head)

print("Output:")
print_list(new_head)
