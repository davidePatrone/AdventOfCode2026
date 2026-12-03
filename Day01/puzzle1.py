## Day 1 - Puzzle 1
# Author: Davide Patrone

import numpy as np

input = np.loadtxt("puzzle01.txt")
unique = np.unique(input)
unique_count = np.zeros_like(unique)

for i,number in enumerate(unique):
    unique_count[i] = np.sum(input == number)
idx = np.argsort(unique_count)[::-1]
idx_top3 = idx[:3]
result = int(np.prod(unique[idx_top3]))
print(result)