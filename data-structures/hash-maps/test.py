my_dict = {'}' : '{' , 'blue' : 'bleu'}

my_tuple = ("hello" , 3 , 2)
list = []

for i in range(3):
    list.append(my_tuple)

top = list[-1]
print(top[0])
