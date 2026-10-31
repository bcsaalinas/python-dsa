def reverse_string(word):
   word = str(word)
   new_word = ""
   for i in range(len(word) -1, -1, -1):
       new_word += word[i]
   return new_word

if __name__ == "__main__":
    print(reverse_string("papoi"))



