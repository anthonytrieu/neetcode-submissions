class Node:
    def __init__(self,key,val):
        self.key, self.val = key, val
        self.prev = self.next = None # initialize prev and next to null

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {} # hash map key -> node

        # create nodes for linked list
        self.left, self.right = Node(0, 0), Node(0, 0) 
        # establish doubly linked list
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev

    def insert(self, node):
        prev = self.right.prev
        nxt = self.right
        prev.next = nxt.prev = node
        node.next = nxt
        node.prev = prev

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key]) # remove node 
            self.insert(self.cache[key]) # insert at MRU
            return self.cache[key].val # return node's val
        return -1 # return -1 otherwise

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key]) # removing if key is present
        self.cache[key] = Node(key, value) # create node and store in cache[key]
        self.insert(self.cache[key]) # insert node near right

        if len(self.cache) > self.cap: 
            lru = self.left.next # node right after "left"
            self.remove(lru) # remove from list
            del self.cache[lru.key] # remove from hash map


