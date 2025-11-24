# Given the head of a singly linked list, return true if it is a palindrome or false otherwise.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def isPalindrome(self, head):
        if not head or not head.next:
            return True

        # 1. Find middle (slow / fast pointers)
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Reverse second half
        prev = None
        curr = slow.next
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. Compare first half and reversed second half
        first, second = head, prev
        while second:  # only need to compare second half
            if first.val != second.val:
                return False
            first = first.next
            second = second.next

        return True


# Build example list: 1 -> 2 -> 2 -> 1
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(2)
head.next.next.next = ListNode(1)

# Check palindrome
obj = Solution()
print(obj.isPalindrome(head))  # Expected: True

# Another example: 1 -> 2
head2 = ListNode(1, ListNode(2))
print(obj.isPalindrome(head2))  # Expected: False
