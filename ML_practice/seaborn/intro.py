import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

sns.scatterplot(data=iris, x="petal_length", y="petal_width",
                hue="species", style="species", s=60)
sns.set_theme(style="whitegrid")

plt.show()