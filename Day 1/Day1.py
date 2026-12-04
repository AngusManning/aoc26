import numpy as np
ids = np.fromfile("Input.txt", np.int32, sep="\n")
id_counts = np.unique_counts(ids)
sorted_ids = id_counts.values[np.argsort(id_counts.counts, descending=False)]
top = sorted_ids[-3:]
bottom = sorted_ids[:3]
print(f"{top=} -> {np.prod(top)}")
print(f"{bottom=} -> {np.prod(bottom)}")

# file = open("Input.txt")
# counts = {}
#
# for id in file:
#     id = int(id)
#     if id in counts:
#         counts[id] += 1
#     else:
#         counts[id] = 1
#
# np.fro()
# top_three = list(counts.items()).sort()[-3:]
# print(f"{top_three=}")
# print(top_three[0] * top_three[1] * top_three[2])