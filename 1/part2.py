from math import prod
from collections import Counter

with open("input.txt", "r") as file:
    content = file.read()
    lines = content.splitlines()
    numbers = [int(line) for line in lines]

    counter = Counter(numbers)
    values = [v[0] for v in counter.most_common()[-3:]]

    print(prod(values))
