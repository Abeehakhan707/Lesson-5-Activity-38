my_set={1,2,3,4,5,6}
print("set :",my_set)
my_set.add(8)
print("updated set :",my_set)
set1=my_set
set2={2,3,4,5}
print("set1",set1)
print("set2",set2)
print("difference")
print(set1.difference(set2))
print("symetric difference")
print(set1.symmetric_difference(set2))