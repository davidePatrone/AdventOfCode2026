## Day 3 - Puzzle 2
# Author: Davide Patrone

def count_squares(patch,tree):
    edge_len = len(patch)
    count = 0

    for rot in range(edge_len-1):
        top_left = patch[0][rot]
        top_right = patch[rot][-1]
        bottom_left = patch[-(rot+1)][0]
        bottom_right = patch[-1][-(rot+1)]
        if top_left == tree and top_right == tree and bottom_left == tree and bottom_right == tree:
            count += 1
    return count

with open("puzzle03.txt","r") as f:
    input = f.read().strip().splitlines()

tree = "#"
num_squares = 0

n_rows = len(input)
n_cols = len(input[0])

for i in range(n_rows):
    for j in range(n_cols):
        row_left = n_rows-i-1
        col_left = n_cols-j-1
        for edge in range(2,min(row_left,col_left)+2):
            # Extract patch
            patch = [r[j:j+edge] for r in input[i:i+edge]]
            # Check for squares
            num_squares += count_squares(patch,tree)
print(num_squares)