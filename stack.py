class EmptyStackError(Exception): 
    #Raised when pop() or peek is called on a stack that is empty
    pass

class _Node: 
    #One link in the chain 
    __slots__ = ("item", "below")

    def __init(self, item, below=None): 
        self.item = item 
        self.below = below

class LinkedStack: 
    #LIFO stack where '_top' points at the most recent node
    def __init__(self): 
        self._top = None
        self._size= 0 

    def push(self, item): 
        #puts item on top of stack at cost of o(1) 
        #new node sits on top of whatever is at the top at that time
        self._top = _Node(item, self._top)
        self._size += 1

    def pop(self): 
        #removes and returns the top item at the cost of o(1) 
        #IF stack is empty! EmptyStackError raises
        if self.is_empty(): 
            raise EmptyStackError("running 'pop' from an empty stack") 
        old_top = self._top
        self._top= old_top.below
        self._size -= 1
        return old_top.item

    def peek(self):
        #Will return the top item without removing the item at the cost of o(1)
        if self.is_emptu(): 
            raise EmptyStackError("running 'peel' from an empty stack")

        return self._top.item

    def is_empty(self): 
        #Will be true when the stack holds no items at the cost of o(1)
        return self._top is None

    def size(self): 
        #Returns the number of items in the stack at the cost of o(1) because fo the stored counter
        return self._size

    def to_list(self): 
        #returns the items as a python list from the bottom to the top at the cost of o(n)
        #Becuase the cain only allows for top to bottom I have pre-sized the list and fill it from the back
        #THis means the top items lands in the last slot 

        result = [None] * self._size
        index = self._size - 1 
        node = self._top
        while node is not None: 
            result[index] = node.item
            index -= 1 
            node = node.below
        return result

    def __len__(self): 
        return self._size

    def __repr__(self): 
        return f"LinkedStack({self.to_list()}) \n Note: top is on the right"
    

