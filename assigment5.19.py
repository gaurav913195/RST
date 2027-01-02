#Q1
import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
a1 = a.reshape(3,-1)
print(a1)


#Q2
import numpy as np
b = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
b1 = b.reshape(-1,4)
print(b1)


#Q3
import numpy as np
c = np.array([1,2,3,4,5,6,7,8,9,10,11,12,8,7,6,5,4,3,2,1])
c1 = c.reshape(4,-1)
print(c1)


#Q4
import numpy as np
v = np.array([1,2,3,4,5,6,7,8,9,10,11,12,5,6,7,8,9,10,11,12])
v1 = v.reshape(-1,5)
print(v1)


#Q5
import numpy as np
z = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12])
z1 = z.reshape(2,3,-1)
print(z1)


#Q6
import numpy as np
s = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12])
s1 = s.reshape(-1,4)
print(s1)


#Q7
import numpy as np
d = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12,25,26,27,28,29,30])
d1 = d.reshape(-1,5)
print(d1)


#Q8
import numpy as np
f = np.array([1,2,3,4,5,6,7,8,9,10,11,12])

s3 = f.reshape(3,4)
s4 = f.reshape(3,-1)

print(s3)
print(s4)


#Q9
import numpy as np
e = np.array([1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12,1,2,3,4,5,6,7,8,9,10,11,12,37,38,39,40])
e1 = e.reshape(-1,4)
print(e1)


#Q10
import numpy as np
v = np.array([1,2,3,4,5,6,7,8,9,10,11,12])

try:
    v1 = v.reshape(-1,-1)
except ValueError:
    print("Value Error: Both dimensions cannot be -1")

v2 = v.reshape(3,-1)
print(v2)