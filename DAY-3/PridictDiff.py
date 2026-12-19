# Predict and prove the difference between a += [3] and a = a + [3] when b = a, using id(). 

a=[1,2]
a += [3]
print("print a",a)
print("for this a += [3] :- ",id(a))
b=a
print("print a after assigin b :-",a)
a = a + [3]
print("print a after assigin b whith op a = a + [3] :-",a)
print("print b:-",b)
print("for this a = a + [3] when b=a :- ",id(b))