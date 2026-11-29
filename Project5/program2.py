#This program will print the grades of the student that you choose.
grades={
    "Thomas": 90,
    "Joey": 99,
    "Billy": 72,
    "Suzy": 97,
    "Leon": 85,
    "Archer": 64,
    "Daisy": 88
}
#Student list
print("The students in the class are: ")
for student in grades.keys():
    print(student)
#Now you get to choose a student to see their grade.
choose=input("Which student would you like to see the grade for? ")
#Now to print the grade for the student you chose.
while choose not in grades.keys():
    print("That student is not on the list. Choose a student from the list above.")
    choose=input("Which student would you like to see the grade for? ")
print(f"{choose} has a grade of {grades[choose]}.")
#This program is similar in a few ways to the debug_5 exercise.