class Node: 
    # object for storing a single node of a linked list 
    data = None
    next = None #next node pointed to 

    def __init__(self, data):
        self.data = data

    def __repr__(self):
        return "<Node data: %s>" % self.data



class LinkedList:
    #singly linked list

    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head == None #returns True if head is None

    def size(self):
        #returns the number of nodes in the list, linear time 


        current = self.head
        count = 0 #count will increment each time we visit a node 

        while current : #this format is the same as: while current != None
            count += 1
            current = current.next
        return count

    def add(self, data):
        #adds a new node, at the head of the list, constant time

        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node


    def search(self, value):
        #search for the first node that matches the value param, otherwise return None
        #linear time 
        current = self.head 
        while current: 
            if current.data == value:
                return current
            current = current.next
        return None

    #linked lists dont have index values naturally
    def insert(self,data,index):
        #inserts a new node, insertion takes constant time
        #finding the one is linear time

        if index == 0:
            self.add(data)
        if index > 0:
            new = Node(data)
            position = index
            current = self.head

            while position > 1:
                current = current.next
                position -= 1
            prev = current 
            next_node = current.next

            prev.next = new
            new.next = next_node


    def remove(self,value):
        #removes the first node with the given value found

        current = self.head 
        prev = current
        
        if self.is_empty():
            return 

        if current.data == value:
            self.head = current.next
            return
        current = current.next

        while current: 
            if current.data == value:
                prev.next = current.next
                return
            prev = current
            current = current.next 

    

    def __repr__(self):
        #prints the nodes in a string, linear time
        if self.head is None:
            return "LinkedList (empty)"

        nodes = []
        current = self.head
        single_node = self.head.next is None

        while current:
            if single_node:
                nodes.append("[Head/Tail: %s]" % current.data)
            elif current is self.head:
                nodes.append("[Head: %s]" % current.data)
            elif current.next is None:
                nodes.append("[Tail: %s]" % current.data)
            else:
                nodes.append("[%s]" % current.data)
            current = current.next

        return " → ".join(nodes) + " → None"

    __str__ = __repr__






l = LinkedList()
l.add(1)
l.add(2)
l.add(3)
l.remove(2)
print(l)