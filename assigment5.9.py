#Q1
import numpy as np
a = np.array([1.0,1.9,1.8,1.7,1.6],dtype=np.float64)
b = a.astype(np.int32)
print(a)
print(a.dtype)
print(b)
print(b.dtype)

#Q2
import numpy as np
c1 = np.array([1.2,1.3,1.4,1.5])
c2 = c1.astype(np.int32)
print(c1)
print(c1.dtype)
print(c2)
print(c2.dtype)

#Q3
import numpy as np
a1 = np.array([1,2,3,4,5,6],dtype=np.int64)
print(a1.dtype)
a2 = a1.astype(np.float64)
print(a2.dtype)

#Q4
import numpy as np
b1 = np.array([10,20,30,40],dtype=np.int32)
b2 = b1.astype(np.float64)
print(b1)
print(b1.dtype)
print(b2)
print(b2.dtype)

#Q5
import numpy as np
d1 = np.array([1.1,1.9,1.8,1.4],dtype=np.float64)
d2 = d1.astype(np.float32)
print(d1)
print(d1.dtype)
print(d2)
print(d2.dtype)

#Q6
import numpy as np
f1 = np.array([1,2,3,4,5])
f2 = f1.astype(np.float32)
print(f1)
print(f1.dtype)
print(f2)
print(f2.dtype)

#Q7
import numpy as np
g1 = np.array([10,20,30,40,50],dtype=np.int64)
print(g1)
print(g1.dtype)
g2 = g1.astype(np.int8)
print(g2)
print(g2.dtype)

#Q8
import numpy as np
z1 = np.array([1.1,1.2,1.3,1.4,1.5],dtype=np.float64)
print(z1)
print(z1.dtype)
z2 = z1.astype(np.int64)
print(z2)
print(z2.dtype)

#Q9
import numpy as np
c = np.array([12,13,15,16,17],dtype=np.int64)
print(c)
print(c.dtype)
c1 = c.astype(np.int32)
print(c1)
print(c1.dtype)

# Q10
import numpy as np

a = np.array([10.75, 20.50, 30.25], dtype=np.float64)

b = a.astype(np.int32)

print("Original Float Array:", a)
print("Converted Integer Array:", b)

c = np.array([100, 200, 300], dtype=np.int64)

d = c.astype(np.int8)

print("Original int64 Array:", c)
print("Converted int8 Array:", d)