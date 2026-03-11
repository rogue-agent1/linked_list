#!/usr/bin/env python3
"""linked_list — Singly + doubly linked list with full operations. Zero deps."""

class SNode:
    __slots__ = ('val', 'next')
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def push_front(self, val):
        self.head = SNode(val, self.head)
        self.size += 1

    def push_back(self, val):
        if not self.head:
            self.head = SNode(val)
        else:
            cur = self.head
            while cur.next: cur = cur.next
            cur.next = SNode(val)
        self.size += 1

    def pop_front(self):
        if not self.head: raise IndexError("empty")
        val = self.head.val
        self.head = self.head.next
        self.size -= 1
        return val

    def reverse(self):
        prev, cur = None, self.head
        while cur:
            cur.next, prev, cur = prev, cur, cur.next
        self.head = prev

    def find(self, val):
        cur, idx = self.head, 0
        while cur:
            if cur.val == val: return idx
            cur, idx = cur.next, idx + 1
        return -1

    def has_cycle(self):
        slow = fast = self.head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
            if slow is fast: return True
        return False

    def __iter__(self):
        cur = self.head
        while cur:
            yield cur.val
            cur = cur.next

    def __repr__(self):
        return " -> ".join(str(x) for x in self) + " -> None"

def main():
    ll = SinglyLinkedList()
    for x in [1, 2, 3, 4, 5]:
        ll.push_back(x)
    print(f"List: {ll}")
    print(f"Size: {ll.size}, Find(3): {ll.find(3)}, Cycle: {ll.has_cycle()}")
    ll.reverse()
    print(f"Reversed: {ll}")
    print(f"Pop front: {ll.pop_front()}")
    print(f"After pop: {ll}")

if __name__ == "__main__":
    main()
