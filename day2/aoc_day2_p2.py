from collections import Counter

def main():
    buffer = ['r', 'o', 'y', 'g', 'b', 'v']
    l = len(buffer)
    idx = 0

    with open("aoc_day2.txt") as file:
        line = file.read().strip()
        count = Counter(line)
        dist = 1
        for i in range(6,0,-1):
            print(buffer[i%l])
            dist += (6 * count[buffer[i%l]]) - 1
        print(dist)
        return dist
        

main()
