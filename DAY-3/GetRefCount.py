# Use sys.getrefcount() to show reference count change as you add and delete references. 

import sys

a=[10,20,30]
print("REF count of a:-",sys.getrefcount(a))
b=a
print("REF count of a after assigning b:-",sys.getrefcount(a))
c=a
print("REF count of a after assigning c:-",sys.getrefcount(a))

del b
print("REF count of a after delete b:-",sys.getrefcount(a))

del c
print("REF count of a after delete c:-",sys.getrefcount(a))