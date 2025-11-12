# Definition for singly-linked list node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        # Create a dummy node to build the result list easily
        dummy = ListNode()
        tail = dummy  # Tail will always point to the last node of merged list

        # Traverse both lists until one becomes empty
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1  # Attach smaller node to the result
                list1 = list1.next  # Move ahead in list1
            else:
                tail.next = list2  # Attach smaller node from list2
                list2 = list2.next  # Move ahead in list2
            tail = tail.next  # Move tail forward

        # If one list still has remaining nodes, attach them
        if list1:
            tail.next = list1
        else:
            tail.next = list2

        # The merged list starts from dummy.next
        return dummy.next


# Helper function to create a linked list from a Python list
def create_linked_list(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for value in arr[1:]:
        current.next = ListNode(value)
        current = current.next
    return head

# Helper function to print a linked list
def print_linked_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    print(result)


# Create linked lists
list1 = create_linked_list([1, 2, 4])
list2 = create_linked_list([1, 3, 4])

# Merge them
obj = Solution()
merged_list = obj.mergeTwoLists(list1, list2)

# Print the merged linked list
print_linked_list(merged_list)
