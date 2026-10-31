#classic parenthesis exercise

def validte_parenthesis(string):
    string = str(string)
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    opens = set(pairs.values())

    #get both char and index while iterating
    for i , char in enumerate(string):
       #if its opening tag
       if char in opens:
           tuple = (char, i) #tuple to store both index and  char itself
           stack.append(tuple)
           top_char = stack[-1]
        #if its closing tag
       if char in pairs:
           if not stack:
               return f"error in position {i}"
           if pairs[char] == top_char[0]: #comparing the key value pairs with the last char we stored in the stack
               stack.pop()
           else:
               return f'error at position {i}' #if it doesnt match the key value pair, that closing tag is wrong, return the index
    if len(stack) > 0:
        return f"error at position {stack[0][1]}" #if after iterating the whole arrray we still have elements on the stack, throw the index of the first error
    else :
        return "Balanceada"










print(validte_parenthesis("2+3-[4-2+x(x-3])}"))

