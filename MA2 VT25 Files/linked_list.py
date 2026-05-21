""" linked_list.py

Student:
Mail:
Reviewed by:
Date reviewed:
"""
class Person: #for Ex7
    def __init__(self, name, pnr):
        self.name = name
        self.pnr = pnr

    def __str__(self):
        return f"{self.name}:{self.pnr}"
    def __lt__(self, other):
        return self.pnr < other.pnr
    def __le__(self, other):
        return self.pnr <= other.pnr
    def __eq__(self,other):
        return self.pnr == other.pnr


class LinkedList:

    class Node:
        def __init__(self, data, succ):
            self.data = data
            self.succ = succ

    def __init__(self):
        self.first = None

    def __iter__(self):            # Discussed in the section on iterators and generators
        current = self.first
        while current:
            yield current.data
            current = current.succ

    def __in__(self, x):           # Discussed in the section on operator overloading
        for d in self:
            if d == x:
                return True
            elif x < d:
                return False
        return False

    def insert(self, x):
        if self.first is None or x <= self.first.data:
            self.first = self.Node(x, self.first)
        else:
            f = self.first
            while f.succ and x > f.succ.data:
                f = f.succ
            f.succ = self.Node(x, f.succ)

    def print(self):
        print('(', end='')
        f = self.first
        while f:
            print(f.data, end='')
            f = f.succ
            if f:
                print(', ', end='')
        print(')')

    # To be implemented

    def length(self):          #   Ex1
        f = self.first
        count = 0
        while f:
            count += 1
            f = f.succ
        return count

    def mean(self):               
        pass

    def remove_last(self):       # Ex2
        f = self.first
        if self.first is None:
            raise ValueError
        if f.succ is None:
            value = f.data
            self.first = None
            return value
        prev = None
        while f.succ != None:
            prev = f
            f = f.succ
        prev.succ = None
        return f.data



    def remove(self, x):
        f = self.first
        prev = None

        while f is not None:
            if f.data == x:
                if prev is None:
                    self.first = f.succ
                else:
                    prev.succ = f.succ
                return True

            prev = f
            f = f.succ

        return False

    def to_list(self):            # Ex4
        f = self.first
        if f == None:
            return []
        else:
            return [f.data] + self.to_list()
        
    

    def __str__(self):            # Ex5
        f = self.first
        text = '('
        if f == None:
            return '()'
        elif f.succ == None:
            return text + str(f.data) + ')'
        text += str(f.data)
        f = f.succ
        while f is not None:
            text += ', ' + str(f.data)
            f = f.succ
            if f == None:
                return str(text) + ')'

    def copy(self):
        result = LinkedList()
        for x in self:
            result.insert(x)
        return result
    ''' Complexity for this implementation: 
    O(n^2)
    iteraite n times
    insert metod iterites n times
    '''

    def copy(self):               # Ex6, Should be more efficient
        lst_copy = LinkedList()
        f = self.first
        if f is None:
            return lst_copy
        lst_copy.first = self.Node(f.data, None)
        current_new = lst_copy.first
        f = f.succ
        while f:
            current_new.succ = self.Node(f.data, None)
            current_new = current_new.succ
            f = f.succ
        return lst_copy    
    ''' Complexity for this implementation:
        O(n)
    '''


def main():
    lst = LinkedList()
    for x in [1, 1, 1, 2, 3, 3, 2, 1, 9, 7]:
        lst.insert(x)
    lst.print()

    # Test code:


if __name__ == '__main__':
    main()
