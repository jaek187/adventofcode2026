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

    distance = 0
    current = 'r'

    for idx, char in enumerate(content):
        distance += distances[current][char]
        current = char

    print(distance)
