#LIST
#structure   [ , , ,]
#heterogeneous
#ordered
#mutable
#allowed duplicate elements
#available indexing 

l1 = [1,2,3,4]
l2 = [1,2,3,4]
print(id(l1))
l1.append(33)
print(l1)
print(id(l1))
print(id(l2))

print(4 in l1)
