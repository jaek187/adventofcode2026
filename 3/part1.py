with open("input.txt", "r") as file:
    content = file.read().strip()
    map = content.splitlines()

    map_width = len(map[0])
    print(f'map_width  {map_width}')

    map_height = len(map)
    print(f'map_height  {map_height}')

    counter = 0
    for y in range(map_height):
        for x in range(map_width):
            tile = map[y][x]

            if tile == "#":
                for next_x in range(x + 1, map_width):
                    next_tile = map[y][next_x]

                    if next_tile == "#":
                        dist = next_x - x
                        expected_y = y + dist

                        if expected_y < map_height:
                            bottom_left = map[expected_y][x]
                            bottom_right = map[expected_y][next_x]

                            if (bottom_left == "#" and bottom_right == "#"):
                                counter += 1

    print(counter)
