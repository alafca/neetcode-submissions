# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head:
            return None
        
        node_list = []

        current_node = head
        while current_node:
            node_list.append(current_node)
            current_node = current_node.next
        
        for i, node in enumerate(node_list[::-1]):
            if i == len(node_list) - 1:
                node.next = None
            else:
                node.next = node_list[::-1][i+1]
        
        return node_list[-1]
        