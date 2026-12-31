# Q1
import numpy as np
a = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int8)
print(a)
print(a.nbytes)
# Q2
import numpy as np
a1 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int32)
print(a1)
print(a1.nbytes)
# Q3
import numpy as np
a3 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int64)
print(a3)
print(a3.nbytes)
# Q4
import numpy as np
a4 = np.array([1,2,3,10,5,6,7,8,9,0,1,2,3,4,5,6,7,8,9,20],dtype=np.int8)
print(a4)
print(a4.nbytes)
# Q5
import numpy as np
a5 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int64)
print(a5)
print(a5.nbytes)
#Q6
import numpy as np
a6 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int8)
print(a6)
print(a6.nbytes)
print(a6.size)
print(a6.itemsize)

#Q7
import numpy as np
a7 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int8)
a8 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.float16)
print(a7)
print(a8)
print(a7.nbytes)
print(a8.nbytes)

#Q8
import numpy as np
a9 = np.array([ 12,14,49,6,46,50,1,2,3,4,
    5,6,7,8,9,10,11,12,13,14,
    15,16,17,18,19,20,21,22,23,24,
    25,26,27,28,29,30,31,32,33,34,
    35,36,37,38,39,40,41,42,43,50],dtype=np.int32)
print(a9)
print(a9.size)
print(a9.nbytes)

#Q9
import numpy as np
a10 = np.array([12,14,49,6,46,50,1,2,3,4,
    5,6,7,8,9,10,11,12,13,14,
    15,16,17,18,19,20,21,22,23,24,
    25,26,27,28,29,30,31,32,33,34,
    35,36,37,38,39,40,41,42,43,50,12,14,49,6,46,50,1,2,3,4,
    5,6,7,8,9,10,11,12,13,14,
    15,16,17,18,19,20,21,22,23,24,
    25,26,27,28,29,30,31,32,33,34,
    35,36,37,38,39,40,41,42,43,50],dtype=np.float64)
print(a10)
print(a10.nbytes)

#Q10
import numpy as np
a11 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int8)
a12 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int16)
a13 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.int64)
a14 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.float32)
a15 = np.array([1,2,3,10,5,6,7,8,9,0],dtype=np.float64)
print(a11.size)
print(a12.size)
print(a13.size)
print(a14.size)
print(a15.size)
print(a11.itemsize)
print(a12.itemsize)
print(a13.itemsize)
print(a14.itemsize)
print(a15.itemsize)
print(a11.nbytes)
print(a12.nbytes)
print(a13.nbytes)
print(a14.nbytes)
print(a15.nbytes)
