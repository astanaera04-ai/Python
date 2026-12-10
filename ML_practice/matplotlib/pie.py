import matplotlib.pyplot as plt
import numpy as np

categories = ["Freshmen", "Sophomores", "Juniors", "Seniors"]
values = np.array([300, 250, 275, 225])
colors = ["red", "yellow", "blue", "green"]

plt.pie(values, colors = colors, labels=categories,
        autopct=lambda p: f"{p:.2f}%",
        shadow=True,
        startangle=90,
        explode=[0,0,1,0])

plt.title("Bro Code College")

plt.show()