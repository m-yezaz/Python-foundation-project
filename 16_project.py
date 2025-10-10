# Personal Calculator :

print(" Choose your choice :\n 1) Add\n 2) Subtract\n 3) Multiply\n 4) Divide\n")

choice=int(input("Enter Your Choice : "))

num1=float(input("enter your first number :"))
num2=float(input("enter your second number :"))


if choice==1:
    result=num1+num2
    print("Result : ",result)

elif choice==2:
    result=num1-num2
    print("Result : ",result)

elif choice==3:
    result=num1*num2
    print("Result : ",result)
   
elif choice==4:
    if (num2==0):
        print("Divison by \'zero\' is not allowed !")
    
    else:
        result=num1/num2
        print("Result : ",result)
else:
    print("Invalid Choice (1-4) / Numbers !")   
    
        







