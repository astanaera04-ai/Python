import matplotlib.pyplot as plt
import numpy as np

a = np.array([1,2,3,4,5,6])
b = ["banana","apple","mango","orange","grape","banana"]

plt.bar(b,a)

plt.xlabel('vague')
plt.ylabel('delicious')
plt.grid(alpha = 0.5)
plt.legend("beko" , loc="upper left")
plt.title('title')

plt.show()