"""이중 연결 리스트. 알려진 노드의 삭제와 맨 앞으로 이동은 O(1)."""
class Node:
    __slots__ = ('value','prev','next','owner')
    def __init__(self,value):
        self.value=value; self.prev=None; self.next=None; self.owner=None

class LinkedList:
    def __init__(self):
        self.head=None; self.tail=None; self.size=0
    def __len__(self): return self.size
    def push_front(self,value):
        node=Node(value); self._front(node); return node
    def _front(self,node):
        node.owner=self; node.prev=None; node.next=self.head
        if self.head is not None: self.head.prev=node
        else: self.tail=node
        self.head=node; self.size+=1
    def push_back(self,value):
        node=Node(value); node.owner=self; node.prev=self.tail
        if self.tail is not None: self.tail.next=node
        else: self.head=node
        self.tail=node; self.size+=1; return node
    def remove(self,node):
        if node.owner is not self: raise ValueError('다른 리스트이거나 이미 삭제한 노드입니다.')
        if node.prev is None: self.head=node.next
        else: node.prev.next=node.next
        if node.next is None: self.tail=node.prev
        else: node.next.prev=node.prev
        self.size-=1; node.prev=None; node.next=None; node.owner=None
        return node.value
    def move_to_front(self,node):
        if node.owner is not self: raise ValueError('이 리스트의 노드가 아닙니다.')
        if node is not self.head: self.remove(node); self._front(node)
    def __iter__(self):
        node=self.head
        while node is not None:
            yield node.value; node=node.next
    def reversed(self):
        node=self.tail
        while node is not None:
            yield node.value; node=node.prev
