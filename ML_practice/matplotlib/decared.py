import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


aylar = [1, 2, 3, 4, 5, 6]
satylym_2025 = [120, 135, 128, 160, 175, 170]
satylym_2026 = [140, 150, 165, 158, 190, 205]

fig, ax = plt.subplots(figsize=(8, 4))

ax.plot(aylar, satylym_2025,
        label='2025',
        color='red',
        linestyle='dashed',
        linewidth=2,
        marker='D')
ax.plot(aylar, satylym_2026,
        marker="s",
        label="2026")

ax.legend(loc  = 'upper right')
ax.set_xlabel('Aylar')
ax.set_ylabel('Satyly')

ax.set_ylim(0, 220)
ax.set_xticks([1, 2, 3, 4, 5, 6])
ax.set_xticklabels(["Қаң", "Ақп", "Нау", "Сәу", "Мам", "Мау"])

ax.grid(alpha=0.3)

plt.show()

