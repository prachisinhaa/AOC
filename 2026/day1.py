from collections import Counter

frequency = Counter()
with open('/Users/prachisinha/AOC/2026/day1.txt', 'r') as file:
    for line in file:
        frequency[int(line.strip())] += 1

print (frequency)
print("---------------------------")
print (sorted(frequency.items(), key = lambda x: x[1], reverse = True))
