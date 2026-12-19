# List every int variable in globals() with its id, ignoring names starting with underscore

age=22
marks=100
name="vishvajit"
height=5.8

for name,value in globals().copy().items():
    
    if not name.startswith('_') and type(value)==int:
        print("Variable Name:", name)
        print("Value:", value)
        print("ID:", id(value))
        print("-" * 30)