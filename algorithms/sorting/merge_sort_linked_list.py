##Code from data-structures/linked-lists/linked-list.py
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

    def node_at(self, index):
        #traverse to a certain node given an index 
        if index == 0:
            return self.head 
        else:
            current = self.head 
            count = 0
            while count < index:
                current = current.next
                count += 1
            return current 

    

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

def merge_sort(linked_list):
    #sorts a linked lists in ascending order
    if linked_list.size() == 1:
        return linked_list
    elif linked_list.head == None:
        return linked_list

    left_half, right_half = split(linked_list)

    left = merge_sort(left_half)
    right = merge_sort(right_half)

    return merge(left, right)


def split(linked_list):
    #split a linked list with a midpoint to sublists
    
    #if there is no linkedlist object, or if the list is empty
    
    if linked_list == None or linked_list.head == None: 
        #if we cant divide the list
        #keep what we recieved on left
        #return None on right 

        left_half = linked_list
        right_half = None
        return left_half, right_half
    else:
        #find the node at the midpoint of the list
        size = linked_list.size()
        mid = size//2
        mid_node = linked_list.node_at(mid -1)

        #left half references the complete list
        #right half is a new list 

        left_half = linked_list
        right_half = LinkedList()


        #put the head of the new list at the node next to the mid 
        right_half.head = mid_node.next
        #put the mid node as the tail of the left list 
        mid_node.next = None 

        return left_half, right_half


def merge(left, right):
    new = LinkedList()

    #fake temporary head 
    new.add(0)

    current = new.head


    #make references for the nodes both on left and right 
    left_head = left.head
    right_head = right.head


    while left_head or right_head:
        # if we finished traversing the left list
        # add the tail node from right 
        if left_head is None: 
            current.next = right_head
            right_head = right_head.next
        #if we finished traversing the right list
        # add the tail node from left
        elif right_head is None: 
            current.next = left_head
            left_head = left_head.next

        #the two lists havent been traversed fully
        else:
            left_data = left_head.data
            right_data = right_head.data

            if left_data < right_data:
                current.next = left_head
                left_head = left_head.next
            else:
                current.next = right_head
                right_head = right_head.next


                
        current = current.next 

    #remove the fake head and point it to 
    #first node of the new list 

    new.head = new.head.next

    return new


LL = LinkedList()
LL.add(19)
LL.add(2)
LL.add(8)
LL.add(1)
LL.add(55)

print(merge_sort(LL))

