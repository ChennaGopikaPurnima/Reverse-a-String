#Simple Program
string="python"
reversed_string=string[::-1]
print(reversed_string)

#using while loop
text=input("enter a string:")
i=len(text)-1
reverse_text=""
while i>=0:
    reverse_text+=text[i]
    i-=1
print("Reversed String:",reverse_text)

#using for loop
text=input("enter a string:")
reverse_text=""
for char in text:
    reverse_text=char+reverse_text
print("Reversed String:",reverse_text)



