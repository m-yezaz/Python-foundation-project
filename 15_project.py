# Student Result 

name=input("enter name of student : ")
marks=int(input("enter the total marks of the student out of 100 : "))

if(marks>=90 and marks<=100):
    print("student passed with A Grade")

elif(marks>71 and marks<=90):
    print("student passed with B Grade")

elif(marks<=70 and marks>=40):
    print("student passed with C Grade")

elif(marks<=39 and marks>=30):
    print("student Just passed")

elif(marks<=29):
    print("student failed ")

else:
    print("Invalid Details !")

print("\\\\Thank You")