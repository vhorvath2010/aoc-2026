with open('day5.in') as file:
    buttons = file.read().replace("[", "").replace("]", "").split(' ')

possible_nums = set([0])
# can do in 3 passes
# pass 1 -> all numbers that can be made with 1 pass
# pass 2 + input from 1 -> all numbers that can be made with 2 passes
# pass 3 + input from 2 = all numbers that can be made with 3 passes

def apply_operation(num: int, operation: str) -> int:
    if "*" in operation:
        mult = int(operation.replace("*", ""))
        return num * mult
    if "/" in operation:
        div = int(operation.replace("/", ""))
        return int(num / div)
    if "->" in operation:
        before, after = operation.split("->")
        return int(str(num).replace(before, after))
    if "oct" in operation:
        return int(oct(num).replace("0o", ""))
    if "bksp" in operation:
        return int(str(num)[:-1] or "0")
    # default case: append
    return int(str(num) + operation)

# part 2: go until we reach steady state
while True:
    next_nums = set(possible_nums) # new in part 2: init with what we already have
    for num in possible_nums:
        for operation in buttons:
            # part 2 inclusion: ignore if > 10000
            next_num = apply_operation(num, operation)
            if next_num < 10000:
                next_nums.add(next_num)
    # no difference, steady state
    if len(next_nums.difference(possible_nums)) == 0:
        break
    possible_nums = next_nums
print(sum(possible_nums))