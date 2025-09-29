list=[1,2,3,"hello",4.5]
print("indexing:",list[0])
print("slicing:",list[1:3])
list.append("world")
print("append:",list)
list.insert(2,"new element")
print("insert:",list)
list.remove("hello")
print("remove:",list)
list.sort(key=lambda x:str(x))
print("sort:",list)
list.extend(["raazia","rabia","asia"])
print("extend:",list)

# Tuple data type
colors=("red","green","blue")
numbers=(1,2,3,4,5)
print(f"{colors}\n{numbers}")