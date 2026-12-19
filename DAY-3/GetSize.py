# Build a variable inspector that prints name, type, id and size (sys.getsizeof) for a dict of values. 

import sys

values={
    "name":'Vishvajit',
    "age":22,
    "is_student":True,
    "marks":"100%"
}

for value,name in values.items():
    print("variable name:- ", name)
    print("Variable value:- ", value)
    print("Type:- ",type(name))
    print("ID:- ", id(value))
    print("Size:- ", sys.getsizeof(value),"bytes")
    print("*"*40)
    