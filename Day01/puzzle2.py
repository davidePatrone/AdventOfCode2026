## Day 1 - Puzzle 2
# Author: Davide Patrone

import numpy as np

input = np.loadtxt("day01.txt")
unique = np.unique(input)
unique_count = np.zeros_like(unique)

for i,number in enumerate(unique):
    unique_count[i] = np.sum(input == number)
idx = np.argsort(unique_count)
idx_top3 = idx[:3]
result = int(np.prod(unique[idx_top3]))
print(result)