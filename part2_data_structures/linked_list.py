"""
linked_list.py

Implements a singly linked list with insertion, deletion, and traversal.

Run:
    python linked_list.py
"""

from typing import Any, Optional


class Node:
    def __init__(self, data: Any):
        self.data = data
        self.next: Optional["Node"] = None


class SinglyLinkedList:
    def __init__(self):
        self.head: Optional[Node] = None

    def insert_at_beginning(self, data: Any) -> None:
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data: Any) -> None:
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete(self, key: Any) -> bool:
        current = self.head
        previous = None

        while current:
            if current.data == key:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            previous = current
            current = current.next

        return False

    def traverse(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

    def search(self, key: Any) -> bool:
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

    def __str__(self):
        return " -> ".join(map(str, self.traverse())) if self.head else "Empty List"


if __name__ == "__main__":
    linked_list = SinglyLinkedList()
    linked_list.insert_at_beginning(10)
    linked_list.insert_at_beginning(5)
    linked_list.insert_at_end(20)
    linked_list.insert_at_end(25)

    print("Linked List:", linked_list)
    print("Traversal:", linked_list.traverse())
    print("Search 20:", linked_list.search(20))
    print("Delete 10:", linked_list.delete(10))
    print("After deletion:", linked_list)