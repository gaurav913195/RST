#Q1
import numpy as np
a = np.array([10, 20, 30, 40, 50], dtype=np.int32)

print("Original Array:", a)
print("Original dtype:", a.dtype)

b = a.astype(np.float32)

print( b)
print( b.dtype)


#Q2
import numpy as np
a1 = np.array([100,200,300,400],dtype=np.int64)
print(a1)
print(a1.dtype)

b1 = a1.astype(np.float64)
print(b1)
print(b1.dtype)

#Q3
import numpy as np
a2 = np.array([10.5,20.5,30.5,40.5],dtype=np.float64)
print(a2)
print(a2.dtype)
b2 = a2.astype(np.int32)
print(b2)
print(b2.dtype)

#Q4
import numpy as np
a3 = np.array([5.8,10.4,15.9,20.2],dtype=np.float64)
print(a3)
print(a3.dtype)

b3 = a3.astype(np.int64)
print(b3)
print(b3.dtype)

#Q5
import numpy as np
a4 = np.array([10,20,30,40],dtype=np.int32)
print(a4)
print(a4.dtype)

b4 = a4.astype(np.float32)
print(b4)
print(b4.dtype)

#Q6
import numpy as np
a5 = np.array([1.25,2.50,3.75,4.25],dtype=np.float64)
print(a5)
print(a5.dtype)
b5 = a5.astype(np.float32)
print(b5)
print(b5.dtype)

#Q7
import numpy as np
a6 = np.array([10,20,30],dtype=np.int64)
print(a6)
print(a6.dtype)
b6 = a6.astype(np.float32)
print(b6)
print(b6.dtype)
print("Original array after conversion:", a6)
print("Original dtype after conversion:", a6.dtype)

#Q8
import numpy as np
a7 = np.array([7.8,9.6,12.4,15.9],dtype=np.float64)
print(a7)
print(a7.dtype)
b7 = a7.astype(np.int32)
# Decimal part is lost during conversion from float64 to int32.
# Only the integer part remains.
print(b7)
print(b7.dtype)

#Q9
import numpy as np

arr = np.array([10, 20, 30, 40])
print("Original Array:", arr)
print("Original dtype:", arr.dtype)

arr = arr.astype(np.float32)
print("\nFloat32 Array:", arr)
print("Float32 dtype:", arr.dtype)

arr = arr.astype(np.float64)
print("\nFloat64 Array:", arr)
print("Float64 dtype:", arr.dtype)

arr = arr.astype(np.int32)
print("\nInt32 Array:", arr)
print("Int32 dtype:", arr.dtype)

#Q10
import numpy as np

arr = np.array([10.75, 20.50, 30.25, 40.90])

print("Original Array:", arr)
print("Original dtype:", arr.dtype)

arr1 = arr.astype(np.int32)

print("Converted Array:", arr1)
print("Converted dtype:", arr1.dtype)

# Information loss occurs because astype(np.int32) removes
# the decimal part and keeps only the integer part.