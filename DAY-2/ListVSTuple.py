# Show mutable vs immutable behaviour: modify a list and a tuple through two references and compare ids.

list1=[10,20,30]
list2=list1

print("list1:-", list1)
print("list2:-", list2)

# list are mutable --> it will change after creation

list1.append(40)
print("list1 append 40:-", list1)
print("list2 append 40:-", list2)
print("list1 id:-" ,id(list1))
print("list2 id:-",id(list2))

tuple1=(10,20,30)
tuple2=tuple1

print("tuple1:-" ,tuple1)
print("tuple2:-",tuple2)

#tuple are immutable ---> cannot change after creation
tuple1=tuple1+(40,)
# after this id will be change 
print("tuple1 append 40:-" ,tuple1)
print("tuple2 append 40:-",tuple2)
print("tuple1 id:-" ,id(tuple1))
print("tuple2 id:-",id(tuple2))