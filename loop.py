import random

queues = []
num_cycles = 10
num_queues = 2
num_probability_of_adding_item = 0.3
num_cycles_until_remove_item = 3


# how many queues
for i in range(num_queues):
    queues.append([])


for counter in range(num_cycles):
    for items_counter in range(len(queues)):

        items_to_keep = filter(
            lambda x: x + num_cycles_until_remove_item > counter, queues[items_counter]
        )

        # remove items from queue
        queues[items_counter] = list(items_to_keep)

        # add items to queue
        if random.random() < num_probability_of_adding_item:
            queues[items_counter].append(counter)

    print(f"After cycle {counter}: {queues}")
    print("")
