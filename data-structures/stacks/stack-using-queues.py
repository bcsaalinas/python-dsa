from collections import deque

class Mystack(object):
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()
    
    def push(self, x:int):
        self.q1.append(x);


