from collections import Counter 

def get_input():
    with open('2026/day2.txt', 'r') as file:
        for line in file:
            return line.strip()
    


instructions = get_input()
#instructions = 'vrvbvg' 
# -> rvvvbg -> 6 + 5 + 12 + 5 + 5
# groovyyoyo -> rvgyyyoooo -> 6 + 5 + 4 + 5 + 6*2 + 5 + 6*3 = 55
#print(instructions)


#part 1
position = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
prev, steps = 'r', 0
for instruction in instructions:
    increment = position[instruction] - position[prev]
    steps += increment if increment > 0 else 6 + increment
    prev = instruction
print("Part 1:", steps)

# part 2
frequency = Counter()
for letter in instructions: 
    frequency[letter] += 1

order = 'rvbgyo'
prev, part2 = 'r', 0
for pos in order:
    if pos in frequency:
        increment = position[pos] - position[prev]
        part2 += increment if increment > 0 else 6 + increment
        part2 += (frequency[pos] - 1) * 6
        prev = pos
print("Part 2:", part2)
print("easy part 2", len(instructions) * 6 - 5)

        