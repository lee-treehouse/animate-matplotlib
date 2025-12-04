import random

import numpy as np
from matplotlib import animation, pyplot as plt

queues = []
queue_labels = []

num_cycles = 120
num_queues = 6
num_probability_of_adding_items = 0.6
num_min_items_to_add = 1
num_max_items_to_add = 7
max_jobs_worked_per_cycle = 3

# Step 4 Create figure
fig, ax = plt.subplots(figsize=(12, 6))

chart_title = f"{num_cycles} Cycles - arrival probability {num_probability_of_adding_items} - arrival size {num_min_items_to_add}-{num_max_items_to_add} - max jobs worked per cycle {max_jobs_worked_per_cycle}"

plt.title(chart_title)
ax.set_xlabel(
    "Next task would be calculate latency and plot it alongside", fontweight="bold"
)
ax.set_ylabel("Items in queue", fontweight="bold")


# how many queues
for i in range(num_queues):
    queues.append([])
    queue_labels.append(f"Queue {i+1}")


artists = []

for counter in range(num_cycles):
    # for each queue
    for items_counter in range(len(queues)):
        items = queues[items_counter]

        # remove the max_jobs_worked_per_cycle oldest jobs from queue
        for _ in range(min(max_jobs_worked_per_cycle, len(items))):
            items.pop(0)

        # add new jobs to queue
        if random.random() < num_probability_of_adding_items:
            for _ in range(random.randint(num_min_items_to_add, num_max_items_to_add)):
                queues[items_counter].append(counter)

    array_containing_queue_sizes = [len(queue) for queue in queues]
    print(array_containing_queue_sizes)
    container = ax.barh(queue_labels, array_containing_queue_sizes, color=["tab:green"])
    artists.append(container)


# Step 9 Create animation using artist animation

ani = animation.ArtistAnimation(fig=fig, artists=artists, interval=200, repeat=False)

# Step 10 Show plot

plt.show()
