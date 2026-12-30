class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head):
        if head is None or head.next is None:
            return head

        new_head = self.reverseList(head.next)
        head.next.next = head
        head.next = None

        return new_head


if __name__ == "__main__":
    # Create linked list: 1 -> 2 -> 3 -> 4 -> 5
    head = ListNode(1)
    current = head

    for value in [2, 3, 4, 5]:
        current.next = ListNode(value)
        current = current.next

    reversed_head = Solution().reverseList(head)

    while reversed_head:
        print(reversed_head.val, end=" -> ")
        reversed_head = reversed_head.next

    print("None")