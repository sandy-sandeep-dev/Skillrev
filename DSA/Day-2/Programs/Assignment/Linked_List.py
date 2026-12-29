class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    def delete_node(self, key):
        current = self.head

        if current is not None and current.data == key:
            self.head = current.next
            return

        previous = None

        while current is not None and current.data != key:
            previous = current
            current = current.next

        if current is None:
            print("Element not found")
            return

        previous.next = current.next

    def search(self, key):
        current = self.head
        index = 0

        while current is not None:
            if current.data == key:
                print("Element found at position:", index)
                return

            current = current.next
            index += 1

        print("Element not found")



linked_list = LinkedList()
linked_list.insert_at_beginning(5)
linked_list.insert_at_end(10)
linked_list.insert_at_end(20)
linked_list.insert_at_end(30)
print("Original Linked List:")
linked_list.display()
print("\nSearching:")
linked_list.search(20)
linked_list.delete_node(20)
print("\nAfter Deletion:")
linked_list.display()
print("\nSearching after deletion:")
linked_list.search(20)
print("\nAdditional Search:")
linked_list.search(30)
linked_list.search(100)

