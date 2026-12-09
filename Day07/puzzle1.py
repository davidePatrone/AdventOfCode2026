## Day 7 - Puzzle 1
# Author: Davide Patrone

import re

def solve_line(key,eq_dict):
    line = eq_dict[key]

    if bool(re.search(r"\bat\b",line)):
        # A = k
        res_str = line.split()[-1]
        res = [int(x) for x in res_str.split(',')]
    elif bool(re.search(r"\bfrom\b",line)):
        # A = B + k
        chopped = line.split()
        k = [int(x) for x in chopped[2].split(',')]
        b_str = chopped[4]
        b = solve_line(b_str,eq_dict)
        res = [b[0] + k[0], b[1] + k[1]]
    elif bool(re.search(r"\bbetween\b",line)):
        # A = (B + C)/2
        chopped = line.split()
        b_str = chopped[3]
        c_str = chopped[5]
        b = solve_line(b_str,eq_dict)
        c = solve_line(c_str,eq_dict)
        res = [(b[0] + c[0])/2, (b[1] + c[1])/2]
    return res



with open("puzzle07.txt","r") as f:
    input = f.read().strip().splitlines()

# One key,value pair per equation
eq_dict = {}
for eq in input:
    unknown = eq.split(maxsplit=1)[0]
    eq_dict[unknown] = eq

shovel_loc = solve_line("SHOVEL",eq_dict)
print(f'{shovel_loc[0]},{shovel_loc[1]}')