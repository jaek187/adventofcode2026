from collections import Counter

with open("input.txt", "r") as file:
    content = file.read().strip()
    series = 'roygbv' * 2

    distances = {}
    for start_idx, char in enumerate(series):
        distances[char] = {}

        for finish_idx in range(len(series)):
            d = finish_idx - start_idx
            if d <= 0:
                d += 6
            distances[char][series[finish_idx]] = d

    counter = Counter(content)
    better_distance = 0
    prev = 'r'

    for char in 'roygbv':
        distances_for_char = distances[char]
        best_next_char = max(distances_for_char, key=distances_for_char.get)

        while best_next_char in counter.elements():
            counter[best_next_char] -= 1
            better_distance += distances[best_next_char][prev]
            prev = char

    print(better_distance)
