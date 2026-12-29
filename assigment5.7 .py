#Q1
import numpy as np
a = np.array([1,2,3,4,5],dtype=np.int8)
print(a)

#Q2
import numpy as np
a1 = np.array([10,11,12,13,14],dtype=np.int16)
print(a1)

#Q3
import numpy as np
a2 = np.array([11,5,12,15,16],dtype=np.int32)
print(a2)

#Q4
import numpy as np
a3 = np.array([1,4,2,8,0],dtype=np.int64)
print(a3)
#Q5
import numpy as np
a = np.array([1,2,3,4,5],dtype=np.int8)
a1 = np.array([10,11,12,13,14],dtype=np.int16)
a2 = np.array([11,5,12,15,16],dtype=np.int32)
a3 = np.array([1,4,2,8,0],dtype=np.int64)
print(a.dtype)
print(a.itemsize)
print(a1.dtype)
print(a1.itemsize)
print(a2.itemsize)
print(a2.dtype)
print(a3.itemsize)
print(a3.dtype)

#Q6
import numpy as np

a = np.array([-128, -127, -126, 126, 127], dtype=np.int8)

print(a)

#Q7
import numpy as np
s = np.array([1,2,3,4,5,6,0,255],dtype=np.uint8)
print(s)
print(s.dtype)
#Q8
import numpy as np
x = np.array([1,2,3,4,5,6],dtype=np.uint8)
print(x)
print(x.dtype)
print(x.itemsize)
#Q9
import numpy as np
y = np.array([1,2,3,4,5,6,7,8,9],dtype=np.int8)
y1 = np.array([12,14,17,19,11],dtype=np.int16)
print(y)
print(y.itemsize)
print(y1)
print(y1.itemsize)
print("int8 Total Memory:", y.itemsize * y.size, "bytes")
print("int16 Total Memory:", y1.itemsize * y1.size, "bytes")
#Q10
import numpy as np
y1 = np.array([1,2,3,4,5,6,7,8,9],dtype=np.int8)
y2 = np.array([1,2,3,4,5,6,7,8,9],dtype=np.int16)
y3 = np.array([1,2,3,4,5,6,7,8,9],dtype=np.int32)
y4 = np.array([1,2,3,4,5,6,7,8,9],dtype=np.int64)
print(y1)
print(y1.dtype)
print(y1.itemsize)
print(y2)
print(y2.dtype)
print(y2.itemsize)
print(y3)
print(y3.dtype)
print(y3.itemsize)
print(y4)
print(y4.dtype)
print(y4.itemsize)
