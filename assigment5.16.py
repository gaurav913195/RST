# Q1
import numpy as np
a1 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
a2 = a1.reshape(3,4)
print(a2)

#Q2
import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
a1 = a.reshape(4,5)
print(a1)

#Q3
import numpy as np
b = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
b1 = b.reshape(2,6)
print(b1)

#Q4
import numpy as np
c = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
c1 = c.reshape(4,3)
print(c1)

#Q5
import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
a1 = a.reshape(5,4)
print(a1)

#Q6
import numpy as np

c = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
try:
    c1 = c.reshape(5, 3)
except ValueError:
    print("Cannot reshape array of size 12 into shape (5, 3)")
else:
    print(c1)

#Q7
import numpy as np
t = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print(t)
print(t.size)
print(t.shape)
print(t.ndim)

#Q8
import numpy as np
s = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15])
s1 = s.reshape(3,5)
print(s1)

#Q9
import numpy as np
x = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12])
x1 = x.reshape(4,6)
print(x1)

#Q10
import numpy as np
z = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12,25,26,27,28,29,30])
z1 =  z.reshape(5,6)
z2 = z.reshape(2,15)
print(z1)
print(z2)
