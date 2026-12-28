class Stack:
    def __init__(self, items=None):
        self.items = list(items) if items is not None else []

    def is_empty(self):
        return not self.items

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty!")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty!")
        return self.items[-1]

    def size(self):
        return len(self.items)

    def __str__(self):
        return str(self.items)