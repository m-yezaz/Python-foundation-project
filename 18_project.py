# Spam Comment detection

s1="make a lot of money"
s2="click this"
s3="Buy now"
s4="subscribe it"
comment=input("Enter your comment : ".lower())

if(s1 in comment) or (s2 in comment) or (s3 in comment) or (s4 in comment):
    print("This Comment is a spam !")

else:
    print("This Comment is not a spam")