#input a word
text = str(input("Enter a String : "))

# Reverse String 

#USing stop values as -1 to iterate in reverse 
revText = text[::-1]
text= revText

print("Reversed of Given String is: ")
print(text)