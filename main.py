# Write a program to reverse the string entered by the user.
string_to_reverse=input("Enter the string you want to reverse: ")
#for i in reversed(string_to_reverse):
    #print(i)

for j in reversed(range(len(string_to_reverse))):
    print(string_to_reverse[j],end=" ")