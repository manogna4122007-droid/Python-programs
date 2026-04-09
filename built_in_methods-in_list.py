L = [10, 20, 30, 40] 
print("Original List:", L) 
L.append(50) 
print("After append:", L) 
L.insert(2, 25) 
print("After insert:", L) 
L.extend([60, 70]) 
print("After extend:", L) 
L.remove(30) 
print("After remove:", L) 
L.pop() 
print("After pop:", L) 
print("Count of 20:", L.count(20)) 
print("Index of 40:", L.index(40)) 
L.sort() 
print("Sorted list:", L) 
L.reverse() 
print("Reversed list:", L) 
L2 = L.copy() 
print("Copied list:", L2) 
L.clear() 
print("After clear:", L)'
 

