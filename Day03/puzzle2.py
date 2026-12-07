## Day 3 - Puzzle 2
# Author: Davide Patrone

with open("test2_2.txt","r") as f:
    input = f.read().strip().splitlines()

tree = "#"
num_squares = 0
for i,row in enumerate(input):
    for j,char in enumerate(row):
        if char == tree:
            row_left = len(input)-i-1
            col_left = len(row)-j-1
            for edge in range(1,min(row_left,col_left)+1):
                for rot_step in range(row_left):
                    top_right = input[i+rot_step][j+edge]
                    bottom_right = input[i+edge][j-rot_step]
                    bottom_left = input[i+edge-rot_step][j+edge]
                    if top_right==tree and bottom_right==tree and bottom_left==tree:
                        num_squares+=1 
print(num_squares)