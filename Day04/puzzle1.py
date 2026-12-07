## Day 4 - Puzzle 1
# Author: Davide Patrone

def is_min_len(substrings,wildcard):
    sub_len = len(substrings[0])

    # Pad last substring
    if len(substrings[-1]) != sub_len:
        substrings[-1] += wildcard*(sub_len-len(substrings[-1]))

    # Check if it's possible to uniquely reconstruct a working substring
    for idx in range(sub_len):
        c_vec = [substring[idx] for substring in substrings]
        c_unique = list(dict.fromkeys(c_vec))
        if len(c_unique) > 2 or (len(c_unique) == 2 and wildcard not in c_unique):
            return 0
    return 1



with open("puzzle04.txt","r") as f:
    input = f.read().strip().splitlines()

wildcard = "?"
tot_len = 0

for row in input:
    code_len = len(row)
    min_len = code_len
    for sub_len in range(1,code_len+1):
        # Split row into substrings
        substrings = [row[i:min(i+sub_len,code_len)] for i in range(0,code_len,sub_len)]
        substrings = [c for c in substrings if c != '']
        if is_min_len(substrings,wildcard):
            min_len = sub_len
            break
    tot_len += min_len
print(tot_len)