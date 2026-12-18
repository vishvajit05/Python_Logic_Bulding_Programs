# Check whether a string is a valid identifier without using isidentifier(). 

str=input("Enter string:-")

if (str[0].isalpha() or str[0]==" "):
    valid=True
    for ch in str:
        if not (ch.isalnum() or ch==" "):
            valid=False
            break
    if valid:
        print("valid identifier") 
    else:
        print("invalid identifier")  
else:
    print("invalid identifier")  