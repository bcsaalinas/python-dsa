class DynamicArray:
    def __init__(self):
        self.capacity = 2
        self.data = [0] * self.capacity
        self.size = 0
    def instert(self, element):
       if self.size == self.capacity:
           self.capacity *= 2
           new = [0] * self.capacity
           for i in range(self.size):
               new[i] = self.data[i]
           self.data = new
           print("A new array was created")
       self.data[self.size] = element
       self.size += 1
    def pop(self):
       if self.size == 0:
           return None
       target = self.data[self.size -1]
       self.size -=1
       self.data[self.size] = 0

       if self.size <= (self.capacity/3) and self.capacity > 2 :
           new_capacity = max(2, self.capacity //2)
           if new_capacity <= self.size:
               new_capacity = self.size

           new = [0] * new_capacity
           for i in range(self.size):
               new[i] = self.data[i]
           self.data = new
        #    self.capacity = new_capacity
       return target














arr = DynamicArray()
for i in range(16):
    arr.instert(i)

print(arr.size)
print(arr.capacity)
print(arr.data)


for i in range(11):
    print(arr.pop())

print(arr.data)
print(arr.size)
print(arr.capacity)

