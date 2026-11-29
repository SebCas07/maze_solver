#Items join at the tail and leave from the head, so btoh enque an dequeue are o(1)
#while to_list() is O(n)

class EmptyQueueError(Exception): 
    #set off when dequeue() or peek() is called on an empty queue
    pass 

class _Node: 
    #One link in the chain which is an item plus a reference to the next node 
    #The one that jound the queue right after it 
    __slots__ = ("item", "next")

    def __init__(self, item, next = None): 
        self.item = item
        self.next = next

class LinkedQueue: 
    #FIFO queue 
    def __init__(self): 
        self._head = None
        self._tail = None
        self._size = 0 

    def enqueue(self, item): 
        #add item at the back of the queue with O(1)
        node = _Node(item)
        if self._tail is None: 
            self._head = node
        else: 
            self._tail.next = node
        self._tail = node
        self._size += 1

    def dequeue(self): 
        #Remove and return the front item with o(1) 
        if self._head is None: 
            raise EmptyQueueError("dequeue from empty queue")
        old_head = self._head
        self._head = old_head.next
        if self._head is None: 
            self._tail = None
        self._size -= 1
        return old_head.item 

    def peek(self): 
        #return the front item without removing it o(1) 
        if self._head is None: 
            raise EmptyQueueError("peek at empty queue")
        return self._head.item

    def is_empty(self): 
        #True when the queue holds no items o(1) 
        return self._head is None 

    def size(self): 
        #number of items in the queue with o(1) thanks to the stored counter 
        return self._size

    def to_list(self): 
        #return the items as a new Python list, front to back. O(n) 
        #The chain already runs front to back so a single walk from _head fills the list in the right order

        result = []
        node = self._head
        while node is not None: 
            result.append(node.item)
            node = node.next
        return result

    def __len__(self): 
        return self._size

    def __repr__(self): 
        return f"LinkedQueue({self.to_list()}) \n NOTE: front is on the left"
        