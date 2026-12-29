#Q1
import numpy as np
a = np.array([1.2,1.3,1.5,1.9,1.8])
print(a)

#Q2
import numpy as np
a1 = np.array([1.2,1.3,1.5,1.9,1.8],dtype=np.float32)
print(a1)
#Q3
import numpy as np

a2 = np.array([1.2,1.3,1.5,1.9,1.8],dtype=np.float64)
print(a2)

#Q4
import numpy as np
a3 = np.array([1.2,1.3,1.5,1.9,1.8],dtype=np.float32)
a4 = np.array([1.2,1.3,1.5,1.9,1.8],dtype=np.float64)
print(a3)
print(a4)

#Q5
import numpy as np
a5 = np.array([1.3,1.2,1.1,1.6,1.8])
print(a5.dtype)

#Q6
import numpy as np

a6 = np.array([1.23456789, 2.34567891, 3.45678912], dtype=np.float32)
a7 = np.array([1.23456789, 2.34567891, 3.45678912], dtype=np.float64)

print("Float32:", a6)
print("Float64:", a7)
#Q7
import numpy as np
a8 = np.array([1.2,1.3,1.5,1.9,1.8],dtype=np.float32)
print(a8)
print(a8.dtype)
print(a8.itemsize)
#Q8
import numpy as np
c1 = np.array([1.1,1.2,1.3,1.4,1.5],dtype=np.float64)
print(c1)
print(c1.dtype)
print(c1.itemsize)
#Q9
import numpy as np

a9 = np.array([1.2, 1.3, 1.5, 1.9, 1.8], dtype=np.float32)
a10 = np.array([1.2, 1.3, 1.5, 1.9, 1.8], dtype=np.float64)

print("Float32 dtype:", a9.dtype)
print("Float64 dtype:", a10.dtype)

print("Float32 itemsize:", a9.itemsize)
print("Float64 itemsize:", a10.itemsize)

print("Float32 memory:", a9.nbytes)
print("Float64 memory:", a10.nbytes)
#Q10
import numpy as np

# Creating float32 and float64 arrays
a = np.array([10.25, 20.50, 30.75, 40.25, 50.90], dtype=np.float32)
b = np.array([10.25, 20.50, 30.75, 40.25, 50.90], dtype=np.float64)

# Display arrays
print("Float32 Array:", a)
print("Float64 Array:", b)

# Display dtype
print("\nFloat32 dtype:", a.dtype)
print("Float64 dtype:", b.dtype)

# Display memory per element
print("\nFloat32 itemsize:", a.itemsize, "bytes")
print("Float64 itemsize:", b.itemsize, "bytes")

# Display total memory usage
print("\nFloat32 memory:", a.nbytes, "bytes")
print("Float64 memory:", b.nbytes, "bytes")
