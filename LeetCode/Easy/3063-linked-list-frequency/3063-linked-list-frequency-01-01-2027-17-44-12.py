# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def frequenciesOfElements(self, head: Optional[ListNode]) -> Optional[ListNode]:
        count, curr = dict(), head

        while curr:
            count[curr.val] = count.get(curr.val, 0) + 1
            curr = curr.next

        sentinel = prev = ListNode()
        curr = prev.next
        for _, freq in count.items():
            curr = ListNode(freq)
            prev.next = curr
            prev = curr
            curr = curr.next

        return sentinel.next