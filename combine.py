import random

import numpy as np
from matplotlib import animation, pyplot as plt

queues = []
queue_labels = []

num_cycles = 50
num_queues = 6
num_probability_of_adding_item = 0.6
num_cycles_until_remove_item = 3

# Step 4 Create figure
fig, ax = plt.subplots(figsize=(12, 6))

chart_title = f"Simulation of {num_queues} Queues Over {num_cycles} Cycles - arrival probability {num_probability_of_adding_item} - removal after {num_cycles_until_remove_item} cycles"

plt.title(chart_title)
ax.set_xlabel("Queue", fontweight="bold")
ax.set_ylabel("Items in queue", fontweight="bold")


# how many queues
for i in range(num_queues):
    queues.append([])
    queue_labels.append(f"Queue {i+1}")


artists = []

for counter in range(num_cycles):
    for items_counter in range(len(queues)):

        items_to_keep = filter(
            lambda x: x + num_cycles_until_remove_item > counter, queues[items_counter]
        )

        # remove items from queue
        queues[items_counter] = list(items_to_keep)

        # add items to queue
        # in this arrangement, we are recording the time the item was added to the queue
        # but for expiry, it will be more important when it made it to the front of the queue
        if random.random() < num_probability_of_adding_item:
            queues[items_counter].append(counter)

    array_containing_queue_sizes = [len(queue) for queue in queues]
    # print(array_containing_queue_sizes)
    container = ax.bar(queue_labels, array_containing_queue_sizes, color=["tab:green"])
    artists.append(container)


# Step 9 Create animation using artist animation

ani = animation.ArtistAnimation(fig=fig, artists=artists, interval=200, repeat=False)

# Step 10 Show plot

plt.show()
