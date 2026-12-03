def main():
    buffer = ['r', 'o', 'y', 'g', 'b', 'v']
    l = len(buffer)
    idx = 0
    with open("aoc_day2.txt") as file:
        for line in file:
            line = line.strip()
            for char in line:
                if char == buffer[idx%l]:
                    idx += 6
                else:
                    while char != buffer[idx%l]:
                        idx += 1
            print(idx)
            return idx

main()
