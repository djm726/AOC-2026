from collections import Counter
def main():
    seen = []
    with open("aoc_day1.txt") as file:
        for line in file:
            line = int(line.strip())
            seen.append(line)
        seen_count = Counter(seen)
        top_values = sorted(seen_count, key=seen_count.get, reverse=True)[:3]
        mult = 1
        for value in top_values:
            mult*= value
            print(value)
        print(mult)


main()
