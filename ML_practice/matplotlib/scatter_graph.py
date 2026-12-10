import matplotlib.pyplot as plt
import numpy as np

# scatter graph = Shows the relationship between two variables
#        Helps to identify a correlation (+, -, None)
#        Example: Study hours vs. Test scores

x1 = np.array([0, 1, 1, 2, 3, 4, 5, 6, 7, 7, 8])# Hours studied
x2 = np.array([ 1, 2, 3, 4, 5, 6, 7, 7, 8, 9 , 10])# Hours studied

y1 = np.array([55, 60, 65, 62, 68, 70, 75, 78, 82, 85, 87])# Grades
y2 = np.array([ 65, 62, 68, 90, 95, 98, 82, 85, 87,20,10])# Grades


plt.scatter(x1,y1, color='red',alpha=1, s = 100)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Scatter Plot')
plt.scatter(x2,y2, color='black',alpha=1, s = 100)
plt.legend(['10B', '10C'], loc='upper left')
plt.grid(2)
plt.show()