#list implementation, for this implementation you can declare a new empty list, add , search, delete and extend 
#you cannot directly initalize a list with elements on it yet

class My_list: 
    def __init__(self):
        self.data = []
        self.capacity = 0 #memory simulated capacity
        self.size = 0 #how many actual indexes were using

    def append(self, n):
        if self.capacity == 0:
            self.capacity = 1
            self.data = [0]
            
        elif self.capacity == self.size: 
            self.capacity *= 2
            new = [0] * self.capacity
            for i in range(0,len(self.data)):
                new[i] = self.data[i]
            self.data = new


        self.data[self.size] = n
        self.size = self.size + 1
        print(f"append({n}) -> size: {self.size}, capacity: {self.capacity}")


    def insert(self, index, value):
        if self.capacity == 0: 
            self.capacity = 1
            self.data = [0]

        if index > self.size:
            print("index out of bounds")
            return

        if self.size == self.capacity:
            self.capacity = self.capacity * 2
            new = [0] * self.capacity
            for i in range(0,index):
                new[i] = self.data[i]
            for i in range(index,self.size):
                new[i+1] = self.data[i]
            self.data = new

        else:
            for i in range(self.size-1, index-1, -1):
                self.data[i+1] = self.data[i]
        self.data[index] = value
        self.size = self.size + 1
        print(f"insert({index}, {value}) -> size: {self.size}, capacity: {self.capacity}")


    def remove(self,index):
        if index > self.size:
            print("Index out of bounds")
            return
        if self.size <= int(self.capacity * 0.5):
            self.capacity = int(self.capacity * (3/4))
            new = [0] * self.capacity
            for i in range(0,self.size):
                new[i] = self.data[i]
            self.data = new 
        for i in range(index, self.size-1):
            self.data[i] = self.data[i+1]
        self.size = self.size - 1
        self.data[self.size] = None






            
                





my_arr = My_list()
my_arr.append(2)
my_arr.append(4)
my_arr.append(3)
print(my_arr.data)
my_arr.insert(1,"kk")
print(my_arr.data)
my_arr.insert(0,"alog")
print(my_arr.data)
my_arr.remove(1)
print(my_arr.data)


