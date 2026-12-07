## Day 3 - Puzzle 1
# Author: Davide Patrone

with open("puzzle03.txt","r") as f:
    input = f.read().strip().splitlines()

tree = "#"
num_squares = 0
for i,row in enumerate(input):
    for j,char in enumerate(row):
        if char == tree:
            row_left = len(input)-i-1
            col_left = len(row)-j-1
            for edge in range(1,min(row_left,col_left)+1):
                next_row = input[i+edge]
                if row[j+edge]==tree and next_row[j]==tree and next_row[j+edge]==tree:
                    num_squares+=1 
print(num_squares)
