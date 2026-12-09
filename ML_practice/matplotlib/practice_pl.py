import matplotlib.pyplot as plt
import pandas as pd


# Жылдам стиль (plt)         	Объектілі стиль (ax)
# plt.title() 	            ax.set_title()
# plt.xlabel()             	ax.set_xlabel()
# plt.ylabel()	            ax.set_ylabel()


# plt.plot([1,2,3],[4,5,6])
# plt.plot([3, 7, 5, 9])
#
# plt.xlabel('x values')
# plt.ylabel('y values')
# plt.title('Medi')


fig, ax = plt.subplots()

a = [2,4,6,8]
b = [1,3,5,7]

ax.plot(a, b)
ax.plot([3, 7, 5, 9])
ax.scatter(a, b, c='pink')

ax.set_title('Title')
ax.set_xlabel('xlabel')
ax.set_ylabel('ylabel')



# task1
aylar = [1, 2, 3, 4, 5, 6]
satylym = [120, 135, 128, 160, 175, 170]

ax.plot(aylar, satylym)
ax.scatter(aylar, satylym, c='red')
ax.set_title('Title')
ax.set_xlabel('xlabel')
ax.set_ylabel('ylabel')

plt.show()

