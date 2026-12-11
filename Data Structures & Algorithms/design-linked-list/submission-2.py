class ListNode:
    def __init__(self, val: int, next: ListNode):
        self.val = val
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = None

    def get(self, index: int) -> int:
        count = 0
        current_node = self.head
        while count < index:
            if current_node.next:
                current_node = current_node.next
                count+=1
            else:
                return -1
        return current_node.val
        

    def addAtHead(self, val: int) -> None:
        new_node = ListNode(val, self.head)
        # new_node.next = head
        self.head = new_node
        
        

    def addAtTail(self, val: int) -> None:
        new_node = ListNode(val, None)
        # new_node.next = None

        current_node = self.head
        while current_node.next:
            current_node = current_node.next

        current_node.next = new_node

    def addAtIndex(self, index: int, val: int) -> None:
        new_node = ListNode(val, None)

        count = 0

        current_node = self.head
        while count < index - 1 and current_node.next:
            current_node = current_node.next
            count+=1

        new_node.next = current_node.next
        current_node.next = new_node


    def deleteAtIndex(self, index: int) -> None:
        if not self.head:
            return
        if index == 0:
            self.head = self.head.next
            return
        count = 0
        current_node = self.head
        while current_node and count < index - 1:
            current_node = current_node.next
            count += 1
        if current_node and current_node.next:
            current_node.next = current_node.next.next


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)