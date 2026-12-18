# Swap two numbers using arithmetic, then using XOR, and verify both. 

# swap using arithmetic
a=10
b=20
print("VALUE OF 'a' before swap:-",a)
print("VALUE OF 'b' before Swap:-",b)
a=a+b  #10+20=30
b=a-b   #30-20=10
a=a-b   #30-10=20
print("VALUE OF 'a' after swap:-",a)
print("VALUE OF 'b' after Swap:-",b)

# swap using XOR
c=10
d=20
print("VALUE OF 'c' before swap:-",c)
print("VALUE OF 'd' before Swap:-",d)
# 	     16 8 4 2 1
# 10 -->   0 1  0 1 0  
# 20-->    1 0  1 0 0
# Xor ---> 1  1  1 1 0
# --->>> 16+8+4+2=30
c=c^d  
d=c^d
c=c^d   
print("VALUE OF 'c' after swap:-",c)
print("VALUE OF 'd' after Swap:-",d)