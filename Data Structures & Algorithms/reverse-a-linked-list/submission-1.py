# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        previous = None
        current = head

        while current != None:
            #save
            next_node = current.next
            #reverse
            current.next = previous
            #update
            previous = current
            #advance
            current = next_node

        return previous