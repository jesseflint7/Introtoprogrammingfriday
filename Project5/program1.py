#This is a simple program to count how many vowels are in the message that someone inputs.
message=input("Enter any message you want and I will count the vowels in it: ")
vowels=0
for vowel in message:
    if vowel in "AEIOUaeiou":
        #counting vowels took me a minute to understand but I found some help online to understand it better.
        vowels+=1
print(f"There are {vowels} vowels in your message.")