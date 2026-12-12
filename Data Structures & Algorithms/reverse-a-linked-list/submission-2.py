# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return None
        
        current_node = head
        prev_node = None

        while True:
            if current_node.next == None:
                current_node.next = prev_node
                break
            else:
                next_node = current_node.next
                current_node.next = prev_node

                prev_node = current_node
                current_node = next_node
        
        head = current_node
        return head