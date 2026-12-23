from .errors import EmptyStructureError


class Stack:
    def __init__(self):
        self.stack = []

    def add(self, n):
        self.stack.append(n)

    def remove(self):
        if len(self.stack) == 0:
            raise EmptyStructureError("стек пуст")
        return self.stack.pop()
    
    def find_next(self):
        if len(self.stack) == 0:
            raise EmptyStructureError("стек пуст")
        return self.stack[-1]
    
    def __len__(self):
        return len(self.stack)
    
    def __bool__(self):
        return bool(self.stack)