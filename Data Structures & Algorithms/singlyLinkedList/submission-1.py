class Node:
    def __init__(self, data=0):
        self.data = data
        self.next = None


class LinkedList:
    
    def __init__(self):
        self.head = Node()
        self.tail = self.head
    
    def get(self, index: int) -> int:
        if index < 0:
            return -1
        i = 0
        current = self.head.next
        if current == None:
            return -1
        while(i < index):
            if current.next == None:
                return -1
            current = current.next
            i += 1
        return current.data

    def insertHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head.next
        self.head.next = new_node
        if not new_node.next:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        new_Tail = Node(val)
        self.tail.next = new_Tail
        self.tail = self.tail.next

    def remove(self, index: int) -> bool:
        current = self.head
        i = 0
        while i < index and current.next:
            current = current.next
            i += 1

        if not current.next:
            return False

        if current.next == self.tail:
            self.tail = current

        current.next = current.next.next
        return True

    def getValues(self) -> List[int]:
        values = []
        current = self.head.next 
        while current:
            values.append(current.data)
            current = current.next
        return values
        
