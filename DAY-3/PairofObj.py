# For pairs of values (int, str, list, tuple), report whether they are same object, equal, both or neither. 

pairs=[
    (10,10), #int pair
    ('Python','Python'), #str pair
    ([1,2,3],[1,2,3]), #list pair
    ((1,2),(1,2)),  #tuple pair
    ([10,20],[30,1])   #diff pair
]

for a,b in pairs:
    same_obj= a is b
    equal= a==b
    
    if same_obj and equal:
        result="They are same object and equql"
    elif same_obj:
        result="they are same objects"
    elif equal:
        result="they are equal"
    else:
        result="they are neither same object and equal"
        
    print("value of a:- ", a)
    print("value of b:- ", b)
    print("Result is :- ", result)
    print(">"*30)
    
    