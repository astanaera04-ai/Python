import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(2,2)
x = np.array([1,2,3,4,5,6,7,8,9,10])

ax[0,0].plot(x, x*2, color='red')
ax[0,1].plot(x, x**2, color='blue')
ax[1,0].plot(x, x**3, color='black')
ax[1,1].plot(x, x**4, color='orange')

ax[0,0].set_title('x*2')
ax[0,1].set_title('x**2')
ax[1,0].set_title('x**3')
ax[1,1].set_title('x**4')

plt.show()