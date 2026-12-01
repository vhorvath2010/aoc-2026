# Part 1
input: list[int] = []
with open("day1.in1") as file:
    for line in file:
        input.append(int(line))

# First count
counts = {}
for id in input:
    counts[id] = counts.get(id, 0) + 1

# Find top 3 - heap overkill
top_3 = []
for id, count in counts.items():
    if len(top_3) < 3:
        top_3.append((count, id))
        continue
    # :this-is-fine:
    top_3.append((count, id))
    top_3.remove(min(top_3))
print(top_3)

# Part 2: bottom 3
bot_3 = []
for id, count in counts.items():
    if len(bot_3) < 3:
        bot_3.append((count, id))
        continue
    # :this-is-fine:
    bot_3.append((count, id))
    bot_3.remove(max(bot_3))
print(bot_3)