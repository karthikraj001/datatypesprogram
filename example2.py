a=int(input("Enter a value:"))
print(a, type(a))

b=float(input("Enter a value:"))
print(b, type(b))

c=complex(input("Enter a value:"))
print(c, type(c))

d=int(input("Enter first value:"))
z=int(input("Enter second value:"))
print(d>z, type(d))

e=["apple", "banana", "cherry"]
print(e[0])
print(e, type(e))
e.append("blueberry")
e.pop(2)
print(e)

f=tuple(input("Enter the tuple value:").split())
print(f, type(f))

g=set(input("Enter the set value:").split())
print(g, type(g))
g.add("hi")
print(g)
g.remove("hi")
print(g)

h=frozenset(g)
print(h, type(h))

i=None
print(i, type(i))

j={"name": "karthikraj", "age": 27}
print(j, type(j))
print(j.get("name"))

k= b"laptop"
print(k, type(k))

