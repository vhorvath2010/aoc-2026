from itertools import product

with open("day4.in") as file:
    barcodes = file.read().splitlines()

# Part 1
ans = 0
for barcode in barcodes:
    n = len(barcode)
    # we can do n in worst case
    min_pattern_len = n # 8
    for pattern_len in range(1, n): # 1 to 7
        if min_pattern_len != n:
            # found it!
            continue
        for candidate in product("roygbv", repeat=(pattern_len)):
            candidate_expanded = [candidate[i % pattern_len] for i in range(n)]
            valid_spots = [1 if (barcode[i] == "?" or candidate_expanded[i] == barcode[i]) else 0  for i in range(n)]
            if all(valid_spots):
                min_pattern_len = pattern_len
                break
    ans += min_pattern_len
print(ans)