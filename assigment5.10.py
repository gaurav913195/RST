#Q1
import numpy as np
a = np.array([1,2,3,4,5,6],dtype=np.int8)
print(a)
print(a.itemsize)

#Q2
import numpy as np
a1 = np.array([10,11,12,13,14],dtype=np.int16)
print(a1)
print(a1.itemsize)

#Q3
import numpy as np
a2 = np.array([10,11,12,13,14],dtype=np.int32)
print(a2)
print(a2.itemsize)

#Q4
import numpy as np
a3 = np.array([11,12,13,14,16],dtype=np.int64)
print(a3)
print(a3.itemsize)

#Q5
import numpy as np
a4 = np.array([1.1,1.3,1.6,1.7,1.8],dtype=np.float32)
print(a4)
print(a4.itemsize)

#Q6
import numpy as np
a5 = np.array([1.5,1.8,1.9,1.4],dtype=np.float64)
print(a5)
print(a5.itemsize)

#Q7
import numpy as np

a = np.array([10,20,30], dtype=np.int8)
b = np.array([10,20,30], dtype=np.int16)
c = np.array([10,20,30], dtype=np.int32)
d = np.array([10,20,30], dtype=np.int64)
print(a.itemsize)
print(b.itemsize)
print(c.itemsize)
print(d.itemsize)

#Q8
import numpy as np

a = np.array([10,20,30,40,50], dtype=np.int8)
b = np.array([10,20,30,40,50], dtype=np.int64)

print("Array A:", a)
print("Array A Itemsize:", a.itemsize)

print("Array B:", b)
print("Array B Itemsize:", b.itemsize)

#Q9
import numpy as np

a = np.array([10,20,30,40,50], dtype=np.int32)

print("Array:", a)
print("Dtype:", a.dtype)
print("Itemsize:", a.itemsize)
print("Size:", a.size)
#Q10
import numpy as np

a = np.array([10,20,30,40,50], dtype=np.int32)

print("Array:", a)
print("Itemsize:", a.itemsize, "bytes")
print("Total Elements:", a.size)

total_memory = a.itemsize * a.size

print("Total Array Memory:", total_memory, "bytes")