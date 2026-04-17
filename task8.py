def find_treasure(commands):
    # calculate final coordinates from directions
    x, y = 0, 0
    for cmd in commands:
        if cmd == "Treasure!":
            break
        parts = cmd.split()
        direction = parts[0]
        steps = int(parts[1])
        if direction == "North": y += steps
        elif direction == "South": y -= steps
        elif direction == "East": x += steps
        elif direction == "West": x -= steps
    return x, y