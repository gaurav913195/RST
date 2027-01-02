#Q1
import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
a1 = a.reshape(2,2,3)
print(a1)

#Q2
import numpy as np
s = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12])
s1 = s.reshape(2,3,4)
print(s1)

#Q3
import numpy as np
d = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12])
d1 = d.reshape(4,3,2)
print(d1)

#Q4 
import numpy as np
f = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12,25,26,27,28,29,30])
f1 = f.reshape(2,3,5)
print(f1)

#Q5
import numpy as np
z = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18])
z1 = z.reshape(2,3,3)
print(z1)

#Q6
import numpy as np
x  = np.array([
    [1,2,3,5],
    [4,5,6,8],
    [1,2,3,4]
])
x1 = x.reshape(2,2,3)
print(x1)

#Q7
import numpy as np
c = np.array([
    [
        [1,2,3]
    ],
    [
        [10,12,11]
    ]
])
print(c)

#Q8
import numpy as np
c2 = np.array([
    [
        [1,2,3]
    ],
    [
        [10,12,11]
    ]
])
print(c2.shape)
print(c2.ndim)

#Q9
import numpy as np

s2 = np.array([
    1,2,3,4,5,6,7,8,9,10,11,12,
    13,14,15,16,17,18,19,20,21,22,23,24
])

a = s2.reshape(2,3,4)
b = s2.reshape(4,3,2)

print(a)
print(a.shape)

print(b)
print(b.shape)

#Q10
import numpy as np

marks_3d = np.array([
    [
 
        [91, 94, 89, 95]
    ],
    [

        [93, 96, 91, 97]
    ]
])

print(marks_3d[1, 0, 1])
print(marks_3d.shape)
