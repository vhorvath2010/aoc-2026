with open("day2.in") as file:
    input = file.read()

# Part 1
color_to_pos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
curr = "r"
dist = 0
for next in input:
    curr_pos = color_to_pos.get(curr)
    next_pos = color_to_pos.get(next)
    if curr == next:
        diff = 6
    else:
        diff = (next_pos - curr_pos) % 6
    dist += diff
    curr = next
print(dist)

# Part 2
counts = {}
max_dist = 0
for color in input:
    counts[color] = counts.get(color, 0) + 1
curr = "r"
print(counts)
while counts:
    if curr in counts.keys():
        print(counts[curr])
        max_dist += 6 * counts[curr]
        counts.pop(curr)
    next_diff = 0
    next_color = "?"
    curr_pos = color_to_pos.get(curr)
    for possible_next_color in counts.keys():
        possible_next_pos = color_to_pos.get(possible_next_color)
        diff = (possible_next_pos - curr_pos) % 6
        if diff > next_diff:
            next_color = possible_next_color
            next_diff = diff
    curr = next_color
    max_dist += next_diff
    if curr != '?':
        counts[curr] -= 1
    print(max_dist, next_diff, curr)
    # god this sucks ^
print(max_dist)