"""
stack_queue.py

Implements stack and queue using arrays (Python lists).

Run:
    python stack_queue.py
"""

from typing import Any


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item: Any) -> None:
        self.items.append(item)

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("Pop from empty stack.")
        return self.items.pop()

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("Peek from empty stack.")
        return self.items[-1]

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def size(self) -> int:
        return len(self.items)

    def __str__(self):
        return str(self.items)


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item: Any) -> None:
        self.items.append(item)

    def dequeue(self) -> Any:
        if self.is_empty():
            raise IndexError("Dequeue from empty queue.")
        return self.items.pop(0)

    def front(self) -> Any:
        if self.is_empty():
            raise IndexError("Front from empty queue.")
        return self.items[0]

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def size(self) -> int:
        return len(self.items)

    def __str__(self):
        return str(self.items)


if __name__ == "__main__":
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print("Stack:", stack)
    print("Pop:", stack.pop())
    print("Peek:", stack.peek())

    print()

    queue = Queue()
    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")
    print("Queue:", queue)
    print("Dequeue:", queue.dequeue())
    print("Front:", queue.front())