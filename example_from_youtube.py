# https://www.youtube.com/watch?v=V7t8PfCqsDE

import numpy as np
from matplotlib import animation, pyplot as plt

quarter = ["Company A", "Company B", "Comapny C", "Comapny D"]
rng = np.array([10, 100, 50, 75])
data = np.array([20, 20, 20, 20])

# Step 4 Create figure

fig, ax = plt.subplots(figsize=(12, 6))

# Step 5 Set title and Labels of plot

plt.title("Analysis of Sales of Four Companies in Last Financial Year 2023-24")
ax.set_xlabel("Companies", fontweight="bold")
ax.set_ylabel("Sales in 2023-24", fontweight="bold")

# Step 6 Create artist for aniimation

artists = []

# Step 7 Create color bar

colors = ["tab:blue", "tab:red", "tab:green", "tab:purple"]

# Step 8 Create loop to update data, set container and append artist

for i in range(100):
    data = data + rng
    container = ax.bar(quarter, data, color=colors)
    artists.append(container)

# Step 9 Create animation using artist animation

ani = animation.ArtistAnimation(fig=fig, artists=artists, interval=10, repeat=False)

# Step 10 Show plot

plt.show()
