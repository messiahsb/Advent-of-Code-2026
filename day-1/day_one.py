import os

def main():
    count = {}
    with open("AoC-day1-input.txt", "r", encoding="utf-8") as file:
        numbers = [int(item) for item in file.read().splitlines()]

        for x in numbers:
            count[x] = count.get(x, 0) + 1

    top_three = sorted(count, key=count.get, reverse=True)[:3]

    output = 1
    for i in top_three:
        output *=i

    print("Top 3 Multiplied")
    print(output)

    bottom_three = sorted(count, key=count.get, reverse=False)[:3]

    output = 1
    for i in bottom_three:
        output *=i

    print("Bottom 3 Multiplied")
    print(output)


main()
