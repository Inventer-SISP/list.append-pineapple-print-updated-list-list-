list =['Apple','Banana','Mango','Orange','Grapes']
print("Length of a list:", len(list))
print("First Element:",
     list[0])
print("last Element:",
     list[-1])
list.append('pineapple')
print("updated list:", list)
list.remove('Orange')
print("updated list:", list)
list.sort()
print("sorted list list:", list)
list.pop(2)
print("updated list:", list)
list=list[:3]
print("Sliced list:", list)