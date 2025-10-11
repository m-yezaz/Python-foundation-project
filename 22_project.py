# Find your Number is prime(or)Not :

n=int(input("Enter the Number : "))

for i in range(2,n):
    if(n%i)==0:
        print("It is a Prime Number")
        break

    else:
        print("It is not a Prime Number !")
        break

