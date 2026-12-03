## Day 2 - Puzzle 2
# Author: Davide Patrone

with open("puzzle02.txt","r") as f:
    input = f.read().strip()

waypoints = "roygbv"
n_waypoints = len(waypoints)

## Sort input
curr_pnt = 0
curr = waypoints[curr_pnt] # Red
num = input.count(curr)    # Count number of red
input_new = curr * num     # Put them in right array position

# Repeat for other colors
for i in range(n_waypoints-1):
    curr_pnt = (curr_pnt - 1) % n_waypoints
    curr = waypoints[curr_pnt]
    num = input.count(curr)
    input_new += curr * num
input = input_new

# Compute distance
curr_pnt = 0
dist = 0
for next in input:
    next_pnt = waypoints.index(next)
    if curr_pnt == next_pnt:
        dist += n_waypoints
    else:
        dist += (next_pnt-curr_pnt) % n_waypoints
    curr_pnt = next_pnt
print(dist)