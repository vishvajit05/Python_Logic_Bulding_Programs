# Show that small integers are cached: compare id() of 256 and 257 assigned to two variables each

a=256
b=256

print("id of a:-",id(a))
print("id of b:-",id(b))

c=257
d=257

print("id of c:-",id(c))
print("id of d:-",id(d))

print("id of 256 cached:",id(a)==id(b))
print("id of 257 cached:",id(c)==id(d))