#Q1
import numpy as np
a1 = np.array([1.1,1.2,1.3,1.4,1.5],dtype=np.float32)
print(a1)

#Q2
import numpy as np
a2 = np.array([1.1,1.2,1.3,1.4,1.5],dtype=np.float64)
print(a2)

#Q3
import numpy as np
a3 = np.array([1.1,1.2,1.3,1.4,1.5],dtype=np.float32)
a4 = np.array([1.1,1.2,1.3,1.4,1.5],dtype=np.float32)
print(a3)
print(a3.dtype)
print(a4)
print(a4.dtype)

#Q4
import numpy as np
a5 = np.array([1.1,1.2,1.3,1.4,1.5],dtype=np.float32)
a6 = np.array([1.1,1.2,1.3,1.4,1.5],dtype=np.float64)
print(a5)
print(a5.itemsize)
print(a6)
print(a6.itemsize)

#Q5
import numpy as np
a7 = np.array([1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,1.0],dtype=np.float32)
print(a7)
print(a7.nbytes)

#Q6
import numpy as np
a8 = np.array([1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,1.0],dtype=np.float64)
print(a8)
print(a8.nbytes)

#Q7
import numpy as np
a9 = np.ones((100),dtype=np.float32)
print(a9)
print(a9.dtype)
print(a9.itemsize)
print(a9.nbytes)
a10 = np.ones((100),dtype=np.float64)
print(a10)
print(a10.dtype)
print(a10.itemsize)
print(a10.nbytes)

#Q8
import numpy as np

a11 = np.array([1.2,1.5,1.8,1.4],dtype=np.float32)

print(a11)
print(a11.dtype)

a12 = a11.astype(np.float64)

print(a12)
print(a12.dtype)

#Q9
import numpy as np

a13 = np.array([1.2,1.4,1.8,1.9],dtype=np.float64)

print(a13)
print(a13.dtype)

a14 = a13.astype(np.float32)

print(a14)
print(a14.dtype)
#Q10
import numpy as np

a15 = np.array([1.23456789, 2.34567891, 3.45678912], dtype=np.float32)
a16 = np.array([1.23456789, 2.34567891, 3.45678912], dtype=np.float64)

print(a15)
print(a16)
print(a15.dtype)
print(a16.dtype)

print(a15.itemsize)
print(a16.itemsize)

print(a15.nbytes)
print(a16.nbytes)

print(a15[0])
print(a16[0])