## Day 2 - Puzzle 1
# Author: Davide Patrone

with open("puzzle02.txt","r") as f:
    input = f.read().strip()

waypoints = "roygbv"
n_waypoints = len(waypoints)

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