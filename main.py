import random
import string
lenght=int(input("enter the password lenght:"))
character=string.ascii_letters+string.digits+string.punctuation
password="".join(random.choice(character) for i in range(lenght))
print("password is:",password)
#find the string is angram(means the same letter for example silent,lisent)
str1=input("enter the  1st word:")
str2=input("enter the 2nd word:")
if(sorted(str1)==sorted(str2)):
    print("word is angram")
else:
    print("word in not angram")
