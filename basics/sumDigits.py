#We recieve one integer and we sum all of the digits

def sum_digits(number):
    number = abs(number)
    string_num = str(number)
    total = 0
    for char in string_num:
        total += int(char)
    return total



print(sum_digits(-61))
