#Q1
import numpy as np

a = np.array([123, 124, 125, 126, 127], dtype=np.int8)

print(a)

# Q2
import numpy as np

a = np.array([-128, -127, -126, -125, -124], dtype=np.int8)
print(a)

# Q3
import numpy as np

a = np.array([1000, 2000, 3000, 4000, 5000], dtype=np.int16)
print(a)

# Q4
import numpy as np

a = np.array([10, 20, 30, 40, 50], dtype=np.int8)

print(a.dtype)
print(a.itemsize)
# Q5
import numpy as np

a = np.array([120], dtype=np.int8)

result = a + 10

print("Original Array:", a)
print("Result:", result)
# Q6
import numpy as np

a = np.array([120], dtype=np.int16)

result = a + 10

print("Original Array:", a)
print("Result:", result)

# Q7
import numpy as np

print("int8 Minimum:", np.iinfo(np.int8).min)
print("int8 Maximum:", np.iinfo(np.int8).max)

print("int16 Minimum:", np.iinfo(np.int16).min)
print("int16 Maximum:", np.iinfo(np.int16).max)
# Q8
import numpy as np

a = np.array([100, 120, 127], dtype=np.int8)
b = np.array([100, 120, 127], dtype=np.int16)

print("int8 Array:", a)
print("int8 Maximum:", np.iinfo(np.int8).max)

print("int16 Array:", b)
print("int16 Maximum:", np.iinfo(np.int16).max)
# Q9
import numpy as np

a = np.array([1000, 2000, 3000], dtype=np.int32)

result = a + 500

print("Original Array:", a)
print("Result:", result)
print("Data Type:", result.dtype)
# Q10
import numpy as np

a = np.array([10, 20, 30], dtype=np.int8)
b = np.array([10, 20, 30], dtype=np.int16)
c = np.array([10, 20, 30], dtype=np.int32)

print("int8")
print("Bits:", 8)
print("Itemsize:", a.itemsize)
print("Range:", np.iinfo(np.int8).min, np.iinfo(np.int8).max)

print("\nint16")
print("Bits:", 16)
print("Itemsize:", b.itemsize)
print("Range:", np.iinfo(np.int16).min, np.iinfo(np.int16).max)

print("\nint32")
print("Bits:", 32)
print("Itemsize:", c.itemsize)
print("Range:", np.iinfo(np.int32).min, np.iinfo(np.int32).max)